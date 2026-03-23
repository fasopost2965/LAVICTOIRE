<?php
$source = file_get_contents('index.html');

// Extract Header block
$headerStartPos = 0;
$headerEndPos = strpos($source, '<!-- Search Start -->');
$headerBlock = substr($source, 0, $headerEndPos);

// Extract Footer block
$footerStartPos = strpos($source, '<!-- Footer Section Start -->');
$footerBlock = substr($source, $footerStartPos);

$targets = ['index-3.html', 'index-4.html'];

foreach ($targets as $target) {
    if (!file_exists($target)) continue;
    $content = file_get_contents($target);
    
    // Replace header
    $targetHeaderEnd = strpos($content, '<!-- Search Start -->');
    if ($targetHeaderEnd !== false) {
        $content = $headerBlock . substr($content, $targetHeaderEnd);
    }
    
    // Replace footer
    $targetFooterStart = strpos($content, '<!-- Footer Section Start -->');
    if ($targetFooterStart !== false) {
        $content = substr($content, 0, $targetFooterStart) . $footerBlock;
    }
    
    file_put_contents($target, $content);
}
echo "Header and Footer synced successfully.\n";
