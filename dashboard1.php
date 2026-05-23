<?php
session_start();
include "database.php";

if (!isset($_SESSION['user_id'])) {
    header("Location: login.php");
    exit();
}

echo "<h2>Welcome to LMS</h2>";

if ($_SESSION['role'] == 'student') {
    echo "<a href='submit_assignment.php'>Submit Assignment</a> ";
    echo "<a href='view_grades.php'>View Grades</a>";
} else {
    echo "<a href='grade_submissions.php'>Grade Submissions</a> ";
    echo "<a href='post_announcement.php'>Post Announcement</a>";
}
?>
