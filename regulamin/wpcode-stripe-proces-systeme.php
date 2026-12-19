// LYSG: po opłaceniu Procesu w Stripe dopisz kupującą do Systeme z tagiem „Proces”.
// Działa niezależnie od przeglądarki kupującej (Stripe sam powiadamia stronę).
// Adres dla Stripe (Webhooks → Add endpoint, zdarzenie checkout.session.completed):
//   https://letyoursoulglow.net/?rest_route=/lysg/v1/stripe-proces
// WPCode: typ PHP Snippet, „Run Everywhere”.

// Wklej tu „Signing secret” z Stripe (zaczyna się od whsec_):
define( 'LYSG_STRIPE_WHSEC', 'WKLEJ_TUTAJ_whsec' );
define( 'LYSG_SYSTEME_KEY', 'WKLEJ_KLUCZ_API_SYSTEME' );
define( 'LYSG_PROCES_TAG', 2267015 );   // tag „Proces” w Systeme
define( 'LYSG_PROCES_KWOTA', 24700 );   // £247 w pensach

add_action( 'rest_api_init', function () {
	register_rest_route( 'lysg/v1', '/stripe-proces', array(
		'methods'             => 'POST',
		'permission_callback' => '__return_true',
		'callback'            => 'lysg_stripe_proces',
	) );
} );

function lysg_stripe_proces( WP_REST_Request $req ) {
	$payload = $req->get_body();
	$sig     = (string) $req->get_header( 'stripe_signature' );

	// 1. Sprawdź, czy to naprawdę Stripe (podpis + świeżość 5 min).
	$t = ''; $v1 = array();
	foreach ( explode( ',', $sig ) as $part ) {
		$kv = explode( '=', trim( $part ), 2 );
		if ( count( $kv ) !== 2 ) { continue; }
		if ( $kv[0] === 't' ) { $t = $kv[1]; }
		if ( $kv[0] === 'v1' ) { $v1[] = $kv[1]; }
	}
	if ( $t === '' || ! $v1 || abs( time() - (int) $t ) > 300 ) {
		return new WP_REST_Response( array( 'ok' => false, 'error' => 'podpis' ), 400 );
	}
	$expected = hash_hmac( 'sha256', $t . '.' . $payload, LYSG_STRIPE_WHSEC );
	$valid = false;
	foreach ( $v1 as $s ) { if ( hash_equals( $expected, $s ) ) { $valid = true; } }
	if ( ! $valid ) {
		return new WP_REST_Response( array( 'ok' => false, 'error' => 'podpis' ), 400 );
	}

	// 2. Tylko opłacony Proces.
	$ev  = json_decode( $payload, true );
	$obj = isset( $ev['data']['object'] ) ? $ev['data']['object'] : array();
	if ( ( $ev['type'] ?? '' ) !== 'checkout.session.completed'
		|| ( $obj['payment_status'] ?? '' ) !== 'paid'
		|| (int) ( $obj['amount_total'] ?? 0 ) !== LYSG_PROCES_KWOTA ) {
		return new WP_REST_Response( array( 'ok' => true, 'pominiete' => true ), 200 );
	}

	$email = sanitize_email( $obj['customer_details']['email'] ?? '' );
	$name  = sanitize_text_field( $obj['customer_details']['name'] ?? '' );
	$imie  = $name !== '' ? strtok( $name, ' ' ) : '';
	if ( ! is_email( $email ) ) {
		lysg_stripe_proces_mail( 'BŁĄD: brak e-maila w płatności', "Sesja Stripe: " . ( $obj['id'] ?? '?' ) );
		return new WP_REST_Response( array( 'ok' => false, 'error' => 'email' ), 200 );
	}

	// 3. Systeme: utwórz kontakt albo znajdź istniejący, potem dodaj tag.
	$id = lysg_systeme_contact_id( $email, $imie );
	$tag_ok = false;
	if ( $id ) {
		$r = wp_remote_post( 'https://api.systeme.io/api/contacts/' . $id . '/tags', array(
			'headers' => array( 'X-API-Key' => LYSG_SYSTEME_KEY, 'Content-Type' => 'application/json', 'Accept' => 'application/json' ),
			'body'    => wp_json_encode( array( 'tagId' => LYSG_PROCES_TAG ) ),
			'timeout' => 15,
		) );
		$code   = is_wp_error( $r ) ? 0 : wp_remote_retrieve_response_code( $r );
		$tag_ok = ( $code >= 200 && $code < 300 ) || $code === 422; // 422 = tag już jest
	}

	if ( ! $tag_ok ) {
		lysg_stripe_proces_mail( 'BŁĄD: nie dodano do Systeme – dodaj ręcznie',
			"Nowy zakup Procesu, ale Systeme nie przyjął kontaktu.\nImię i nazwisko: $name\nE-mail: $email\nDodaj ją ręcznie z tagiem „Proces”. Stripe spróbuje jeszcze kilka razy sam." );
		return new WP_REST_Response( array( 'ok' => false, 'error' => 'systeme' ), 500 ); // Stripe ponowi
	}

	lysg_stripe_proces_mail( 'Nowy zakup Procesu ♛', "Imię i nazwisko: $name\nE-mail: $email\nDodana do Systeme z tagiem „Proces”." );
	return new WP_REST_Response( array( 'ok' => true ), 200 );
}

function lysg_systeme_contact_id( $email, $imie ) {
	$h = array( 'X-API-Key' => LYSG_SYSTEME_KEY, 'Content-Type' => 'application/json', 'Accept' => 'application/json' );
	$body = array( 'email' => $email );
	if ( $imie !== '' ) { $body['fields'] = array( array( 'slug' => 'first_name', 'value' => $imie ) ); }
	$r = wp_remote_post( 'https://api.systeme.io/api/contacts', array( 'headers' => $h, 'body' => wp_json_encode( $body ), 'timeout' => 15 ) );
	if ( ! is_wp_error( $r ) ) {
		$d = json_decode( wp_remote_retrieve_body( $r ), true );
		if ( ! empty( $d['id'] ) ) { return (int) $d['id']; }
	}
	// Kontakt już istnieje (np. po wyzwaniu): znajdź po e-mailu.
	$r = wp_remote_get( 'https://api.systeme.io/api/contacts?email=' . rawurlencode( $email ), array( 'headers' => $h, 'timeout' => 15 ) );
	if ( is_wp_error( $r ) ) { return 0; }
	$d = json_decode( wp_remote_retrieve_body( $r ), true );
	return ! empty( $d['items'][0]['id'] ) ? (int) $d['items'][0]['id'] : 0;
}

function lysg_stripe_proces_mail( $temat, $tresc ) {
	wp_mail( get_option( 'admin_email' ), 'Proces – ' . $temat, $tresc );
}
