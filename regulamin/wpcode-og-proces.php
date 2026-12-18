// LYSG: podgląd linku (Facebook, WhatsApp, Messenger) dla strony Procesu "Twój ruch"
// WPCode: Add Snippet -> PHP Snippet -> Auto Insert -> Run Everywhere
add_action( 'wp_head', function () {
    if ( ! is_page( 1972 ) ) {
        return;
    }
    $title = 'Twój ruch. Twoja gra. – 6-tygodniowy proces indywidualny';
    $desc  = 'Dla kobiet, które od lat dbają o wszystkich dookoła. 4 sesje online 1:1, osobiste materiały i Twoja własna gra. Głęboka praca. Lekka forma.';
    $img   = 'https://letyoursoulglow.net/wp-content/uploads/2026/12/proces-og-twoj-ruch.jpg';
    $url   = get_permalink();
    echo '<meta name="description" content="' . esc_attr( $desc ) . '">' . "\n";
    echo '<meta property="og:type" content="website">' . "\n";
    echo '<meta property="og:site_name" content="Let Your Soul Glow">' . "\n";
    echo '<meta property="og:locale" content="pl_PL">' . "\n";
    echo '<meta property="og:title" content="' . esc_attr( $title ) . '">' . "\n";
    echo '<meta property="og:description" content="' . esc_attr( $desc ) . '">' . "\n";
    echo '<meta property="og:url" content="' . esc_url( $url ) . '">' . "\n";
    echo '<meta property="og:image" content="' . esc_url( $img ) . '">' . "\n";
    echo '<meta property="og:image:width" content="1200">' . "\n";
    echo '<meta property="og:image:height" content="630">' . "\n";
    echo '<meta property="og:image:alt" content="Marmurowa królowa ze złotą koroną i napis: Twój ruch. Twoja gra.">' . "\n";
    echo '<meta name="twitter:card" content="summary_large_image">' . "\n";
}, 5 );
