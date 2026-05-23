<?php
session_start();
include "database.php";

if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $submission_id = $_POST['submission_id'];
    $score = $_POST['score'];
    $feedback = $_POST['feedback'];

    $stmt = $conn->prepare("UPDATE submissions SET score=?, feedback=? WHERE submission_id=?");
    $stmt->bind_param("isi", $score, $feedback, $submission_id);
    $stmt->execute();

    echo "Graded successfully";
}
?>

<form method="POST">
    <input type="number" name="score" required placeholder="Score">
    <textarea name="feedback" placeholder="Feedback"></textarea>
    <button type="submit">Submit Grade</button>
</form>
