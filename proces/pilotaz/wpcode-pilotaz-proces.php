/*
 * LYSG: Pilotaż Procesu „Twój ruch. Twoja gra.” – odpowiedzi „przed” (sesja I) i „po” (tydzień VI)
 * WPCode: Add Snippet -> PHP Snippet -> Auto Insert / Run Everywhere -> Active.
 * - każda odpowiedź zapisuje się w panelu WordPress: menu „Pilotaż Procesu” (widzisz ją tylko Ty)
 * - dostajesz też maila z odpowiedzią (na adres administratora strony)
 * - odpowiedzi tej samej uczestniczki mają ten sam „kod” (pid), więc łatwo je sparować
 */
add_action('init', function () {
    register_post_type('lysg_pilotaz', array(
        'labels'          => array('name' => 'Pilotaż Procesu', 'singular_name' => 'Odpowiedź'),
        'public'          => false,
        'show_ui'         => true,
        'menu_icon'       => 'dashicons-chart-line',
        'supports'        => array('title', 'editor'),
        'capability_type' => 'post',
        'capabilities'    => array('create_posts' => 'do_not_allow'),
        'map_meta_cap'    => true,
    ));
});

add_action('rest_api_init', function () {
    register_rest_route('lysg/v1', '/proces-pilotaz', array(
        'methods'             => 'POST',
        'permission_callback' => '__return_true',
        'callback'            => function ($req) {
            $d = $req->get_json_params();
            if (!is_array($d)) return new WP_Error('bad', 'bad', array('status' => 400));
            if (!empty($d['www'])) return array('ok' => true); // pułapka na boty

            $ip_key = 'lysg_pil_' . md5((string)($_SERVER['REMOTE_ADDR'] ?? ''));
            if (get_transient($ip_key)) return new WP_Error('wolniej', 'Chwileczkę.', array('status' => 429));
            set_transient($ip_key, 1, 15);

            $t = function ($k, $max = 2000) use ($d) {
                return sanitize_textarea_field(mb_substr((string)($d[$k] ?? ''), 0, $max));
            };
            $typ  = in_array(($d['typ'] ?? ''), array('przed', 'po'), true) ? $d['typ'] : '';
            $imie = sanitize_text_field(mb_substr((string)($d['imie'] ?? ''), 0, 80));
            $pid  = preg_replace('/[^a-z0-9]/', '', strtolower((string)($d['pid'] ?? '')));
            if ($typ === '' || $imie === '') return new WP_Error('brak', 'Brak danych.', array('status' => 400));

            if ($typ === 'przed') {
                if ($t('plan') === '') return new WP_Error('brak', 'Napisz choć jedno zdanie.', array('status' => 400));
                $tekst = "PRZED (sesja I)\n"
                       . "Plan, który odkłada najdłużej: " . $t('plan') . "\n"
                       . "Od kiedy czeka: " . ($t('od_kiedy', 200) ?: '-') . "\n"
                       . "Co zwykle z nim wygrywa: " . ($t('co_wygrywa') ?: '-') . "\n";
                $glowne = $t('plan');
            } else {
                $statusy = array('zaczęłam', 'pierwszy krok', 'ma termin', 'jeszcze czeka', 'zmieniłam plan');
                $zgody   = array('z imieniem', 'bez imienia', 'tylko dla Joanny');
                $status  = in_array(($d['status'] ?? ''), $statusy, true) ? $d['status'] : '-';
                $zgoda   = in_array(($d['zgoda'] ?? ''), $zgody, true) ? $d['zgoda'] : 'tylko dla Joanny (nie wybrała)';
                if ($t('co_sie_stalo') === '') return new WP_Error('brak', 'Napisz choć jedno zdanie.', array('status' => 400));
                $tekst = "PO (tydzień VI)\n"
                       . "Plan z tygodnia I: " . ($t('plan_przed') ?: $t('plan') ?: '-') . "\n"
                       . "Od kiedy czekał: " . ($t('od_kiedy', 200) ?: '-') . "\n"
                       . "Gdzie dziś jest plan: $status\n"
                       . "Co się wydarzyło: " . $t('co_sie_stalo') . "\n"
                       . "Co robi inaczej, gdy ktoś prosi o pomoc: " . ($t('inaczej') ?: '-') . "\n"
                       . "Zdanie dla innych kobiet: " . ($t('zdanie', 1000) ?: '-') . "\n"
                       . "Zgoda na pokazanie: $zgoda\n";
                $glowne = $status . ' · ' . $t('co_sie_stalo');
            }
            $tekst .= "Imię: $imie\nKod uczestniczki: " . ($pid ?: '-') . "\nData: " . current_time('Y-m-d H:i');

            $tytul = $imie . ' · ' . strtoupper($typ) . ' · ' . mb_substr($glowne, 0, 50) . (mb_strlen($glowne) > 50 ? '…' : '');
            wp_insert_post(array(
                'post_type'    => 'lysg_pilotaz',
                'post_status'  => 'private',
                'post_title'   => $tytul,
                'post_content' => $tekst,
            ));
            wp_mail(get_option('admin_email'), 'Pilotaż Procesu – ' . $typ . ' · ' . $imie, $tekst);
            return array('ok' => true);
        },
    ));
});
