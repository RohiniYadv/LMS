<?php
// Database connection code (ensure the database and credentials are correct)
$host = 'localhost';
$dbname = 'lms_db';  // Update with your actual database name
$username = 'root';   // Default XAMPP username for MySQL
$password = '';       // Default XAMPP password for MySQL (empty)

// Create a PDO connection
try {
    $pdo = new PDO("mysql:host=$host;dbname=$dbname", $username, $password);
    $pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
} catch (PDOException $e) {
    echo "Connection failed: " . $e->getMessage();
}
?>
