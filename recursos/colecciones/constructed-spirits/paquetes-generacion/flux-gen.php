<?php
// uso: php artisan tinker --execute="require '/tmp/gen.php';"  con $GLOBALS['jobs']
$svc = app(\App\Services\Marketing\MarketingImageService::class);
$jobs = json_decode(file_get_contents('/tmp/jobs.json'), true);
foreach ($jobs as $slug => $prompt) {
    try { $r = $svc->generate($slug, 'diseno', '4:5', $prompt); echo $slug.' => '.$r['path'].PHP_EOL; }
    catch (\Throwable $e) { echo $slug.' ERROR '.$e->getMessage().PHP_EOL; }
}
