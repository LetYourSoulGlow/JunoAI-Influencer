// LYSG: ukryj przed Google strony wyzwania "Twój ruch" i materiały Procesu (tylko dla uczestniczek)
add_filter( 'wp_robots', function ( $robots ) {
    if ( is_page( array(
        1911, 1912, 1913, 1914, 1915, 1916, 1929, // wyzwanie "Twój ruch"
        1933, 1936, 1937, 1941, 1951, 1960, 1961, // Proces: sesje, decyzja, tygodnie III–VI
        1973, 1987                               // Proces: powitanie po zapisie, Dziękuję z formularzem
    ) ) ) {
        $robots['noindex']  = true;
        $robots['nofollow'] = true;
    }
    return $robots;
} );
