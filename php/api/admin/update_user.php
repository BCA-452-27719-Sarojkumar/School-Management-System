<?php
require_once '../../config.php';
header('Content-Type: application/json');
requireRole('admin');

$conn = getDBConnection();
$admin_id = $_SESSION['user_id'];

// Get POST data
$input = json_decode(file_get_contents('php://input'), true);

if (!isset($input['user_id'])) {
    echo json_encode(['success' => false, 'message' => 'User ID is required']);
    exit();
}

$user_id = intval($input['user_id']);

// Build update query dynamically based on provided fields
$updates = [];
$params = [];
$types = "";

$allowed_fields = [
    'name' => 's',
    'email' => 's',
    'role' => 's',
    'status' => 's',
    'student_id' => 's',
    'course' => 's',
    'year_level' => 's',
    'department' => 's',
    'office_location' => 's',
    'office_hours' => 's'
];

foreach ($allowed_fields as $field => $type) {
    if (isset($input[$field])) {
        $updates[] = "$field = ?";
        $params[] = sanitizeInput($input[$field]);
        $types .= $type;
    }
}

// Handle password separately if provided
if (isset($input['password']) && !empty($input['password'])) {
    $updates[] = "password = ?";
    $params[] = password_hash($input['password'], PASSWORD_BCRYPT);
    $types .= "s";
}

if (empty($updates)) {
    echo json_encode(['success' => false, 'message' => 'No fields to update']);
    exit();
}

// Add user_id to params for WHERE clause
$params[] = $user_id;
$types .= "i";

$sql = "UPDATE users SET " . implode(", ", $updates) . " WHERE id = ?";
$stmt = $conn->prepare($sql);
$stmt->bind_param($types, ...$params);

if ($stmt->execute()) {
    // Log action
    logAction($conn, $admin_id, "Updated user ID: $user_id", 'users', $user_id);
    
    echo json_encode([
        'success' => true,
        'message' => 'User updated successfully'
    ]);
} else {
    echo json_encode([
        'success' => false,
        'message' => 'Failed to update user: ' . $stmt->error
    ]);
}

$conn->close();
?>
