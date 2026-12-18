/*
 * LYSG: okienko „Moje największe odkrycie” z dnia 5 wyzwania „Twój ruch”
 * WPCode: Add Snippet -> PHP Snippet -> Auto Insert / Run Everywhere -> Active.
 * - każda odpowiedź zapisuje się w panelu WordPress: menu „Odkrycia Twój ruch”
 * - dostajesz też maila z odpowiedzią (na adres administratora strony)
 * - formularz nie zbiera e-maili; imię jest opcjonalne
 */
add_action('init', function () {
    register_post_type('lysg_odkrycie', array(
        'labels'          => array('name' => 'Odkrycia Twój ruch', 'singular_name' => 'Odkrycie'),
        'public'          => false,
        'show_ui'         => true,
        'menu_icon'       => 'dashicons-star-filled',
        'supports'        => array('title', 'editor'),
        'capability_type' => 'post',
        'capabilities'    => array('create_posts' => 'do_not_allow'),
        'map_meta_cap'    => true,
    ));
});

add_action('rest_api_init', function () {
    register_rest_route('lysg/v1', '/twoj-ruch-odkrycie', array(
        'methods'             => 'POST',
        'permission_callback' => '__return_true',
        'callback'            => function ($req) {
            $d = $req->get_json_params();
            if (!is_array($d)) return new WP_Error('bad', 'bad', array('status' => 400));
            if (!empty($d['www'])) return array('ok' => true); // pułapka na boty

            // prosta blokada: jedno wysłanie na 20 sekund z jednego adresu
            $ip_key = 'lysg_odk_' . md5((string)($_SERVER['REMOTE_ADDR'] ?? ''));
            if (get_transient($ip_key)) return new WP_Error('wolniej', 'Chwileczkę.', array('status' => 429));
            set_transient($ip_key, 1, 20);

            $odkrycie = sanitize_textarea_field(mb_substr((string)($d['odkrycie'] ?? ''), 0, 2000));
            $zmiana   = sanitize_textarea_field(mb_substr((string)($d['zmiana'] ?? ''), 0, 2000));
            $imie     = sanitize_text_field(mb_substr((string)($d['imie'] ?? ''), 0, 80));
            $dzien    = in_array((string)($d['dzien'] ?? ''), array('1', '2', '3', '4', '5'), true) ? (string)$d['dzien'] : '';
            $zgody    = array('z imieniem', 'bez imienia', 'tylko dla Joanny');
            $zgoda    = in_array((string)($d['zgoda'] ?? ''), $zgody, true) ? (string)$d['zgoda'] : 'tylko dla Joanny (nie wybrała)';

            if ($odkrycie === '') {
                return new WP_Error('brak', 'Napisz choć jedno zdanie.', array('status' => 400));
            }

            $tekst = "Największe odkrycie: $odkrycie\n"
                   . "Najważniejszy dzień: " . ($dzien ?: '-') . "\n"
                   . "Co zmienić / dodać: " . ($zmiana ?: '-') . "\n"
                   . "Imię: " . ($imie ?: '-') . "\n"
                   . "Zgoda na pokazanie: $zgoda\n"
                   . "Data: " . current_time('Y-m-d H:i');

            $tytul = mb_substr($odkrycie, 0, 60) . (mb_strlen($odkrycie) > 60 ? '…' : '');
            wp_insert_post(array(
                'post_type'    => 'lysg_odkrycie',
                'post_status'  => 'private',
                'post_title'   => ($imie ?: 'Anonimowo') . ' · ' . $tytul,
                'post_content' => $tekst,
            ));

            wp_mail(get_option('admin_email'), 'Twój ruch – nowe odkrycie · ' . ($imie ?: 'anonimowo'), $tekst);
            return array('ok' => true);
        },
    ));
});
