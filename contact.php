<?php
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $to = 'contact@groupelavictoire.com';
    $name    = htmlspecialchars(strip_tags($_POST['name'] ?? ''));
    $email   = filter_var($_POST['email'] ?? '', FILTER_SANITIZE_EMAIL);
    $phone   = htmlspecialchars(strip_tags($_POST['phone'] ?? ''));
    $subject = htmlspecialchars(strip_tags($_POST['sub'] ?? 'Message du site web'));
    $message = htmlspecialchars(strip_tags($_POST['message'] ?? ''));

    if (empty($name) || !filter_var($email, FILTER_VALIDATE_EMAIL) || empty($message)) {
        http_response_code(400);
        echo json_encode(['status' => 'error', 'message' => 'Veuillez remplir tous les champs obligatoires.']);
        exit;
    }

    $headers  = "From: $name <$email>\r\n";
    $headers .= "Reply-To: $email\r\n";
    $headers .= "Content-Type: text/plain; charset=UTF-8\r\n";

    $body  = "Nouveau message depuis le site La Victoire\n\n";
    $body .= "Nom : $name\n";
    $body .= "Email : $email\n";
    $body .= "Téléphone : $phone\n";
    $body .= "Objet : $subject\n\n";
    $body .= "Message :\n$message\n";

    if (mail($to, "[$subject] - Message de $name", $body, $headers)) {
        echo json_encode(['status' => 'success', 'message' => 'Votre message a bien été envoyé. Nous vous répondrons dans les plus brefs délais.']);
    } else {
        http_response_code(500);
        echo json_encode(['status' => 'error', 'message' => 'Une erreur est survenue. Veuillez réessayer ou nous contacter directement par email.']);
    }
} else {
    header('Location: contact.html');
    exit;
}
