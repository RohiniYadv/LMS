<?php
include "database.php";

$result = $conn->query("SELECT score FROM submissions WHERE score IS NOT NULL");
$scores = [];

while ($row = $result->fetch_assoc()) {
    $scores[] = $row['score'];
}

echo json_encode([
    'labels' => range(0, 100, 10),
    'scores' => array_count_values($scores)
]);
?>
