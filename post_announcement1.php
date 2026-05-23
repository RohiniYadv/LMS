<?php
session_start();
include "database.php";

if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $course_id = $_POST['course_id'];
    $text = $_POST['text'];

    $stmt = $conn->prepare("INSERT INTO announcements (course_id, text) VALUES (?, ?)");
    $stmt->bind_param("is", $course_id, $text);
    $stmt->execute();

    echo "Announcement posted!";
}
?>

<form method="POST">
    <input type="text" name="text" required placeholder="Announcement">
    <button type="submit">Post</button>
</form>
