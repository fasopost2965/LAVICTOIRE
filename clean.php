<?php
$files = glob('*.html');
foreach ($files as $file) {
    $content = file_get_contents($file);
    // Remove HTTrack comments
    $content = preg_replace('/<!-- Mirrored from.*?-->\r?\n?/', '', $content);
    
    // Replace Titles and Specific Phrases
    $content = str_replace('Kidza- Kindergarten & School HTML5 Template', 'La Victoire - Ecole Privée', $content);
    
    // Replace exact word Kidza
    $content = preg_replace('/\bKidza\b/', 'La Victoire', $content);
    
    // Replace emails
    $content = str_replace(['kidza@gmial.com', 'helloseoz@gmial.com', 'hellokidza@gmail.com', 'kidza@gmail.com'], 'contact@lavictoire.ma', $content);
    
    file_put_contents($file, $content);
}
echo "Clean done for " . count($files) . " files.\n";
