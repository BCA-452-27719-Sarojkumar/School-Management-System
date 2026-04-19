<?php
require_once '../../config.php';
header('Content-Type: application/json');
requireRole('admin');

$conn = getDBConnection();
$user_id = $_SESSION['user_id'];

// Get POST data
$input = json_decode(file_get_contents('php://input'), true);

// Validate required fields
$required = ['name', 'email', 'password', 'role'];
foreach ($required as $field) {
    if (!isset($input[$field]) || empty($input[$field])) {
        echo json_encode(['success' => false, 'message' => "Field '$field' is required"]);
        exit();
    }
}

$name = sanitizeInput($input['name']);
$email = sanitizeInput($input['email']);
$password = $input['password'];
$role = $input['role'];
$status = isset($input['status']) ? $input['status'] : 'active';

// Optional fields based on role
$student_id = isset($input['student_id']) ? sanitizeInput($input['student_id']) : null;
$course = isset($input['course']) ? sanitizeInput($input['course']) : null;
$year_level = isset($input['year_level']) ? sanitizeInput($input['year_level']) : null;
$department = isset($input['department']) ? sanitizeInput($input['department']) : null;
$office_location = isset($input['office_location']) ? sanitizeInput($input['office_location']) : null;
$office_hours = isset($input['office_hours']) ? sanitizeInput($input['office_hours']) : null;

// Validate email format
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    echo json_encode(['success' => false, 'message' => 'Invalid email format']);
    exit();
}

// Check if email already exists
$stmt = $conn->prepare("SELECT id FROM users WHERE email = ?");
$stmt->bind_param("s", $email);
$stmt->execute();
if ($stmt->get_result()->num_rows > 0) {
    echo json_encode(['success' => false, 'message' => 'Email already exists']);
    exit();
}

// Check if student_id already exists (if provided)
if ($student_id) {
    $stmt = $conn->prepare("SELECT id FROM users WHERE student_id = ?");
    $stmt->bind_param("s", $student_id);
    $stmt->execute();
    if ($stmt->get_result()->num_rows > 0) {
        echo json_encode(['success' => false, 'message' => 'Student ID already exists']);
        exit();
    }
}

// Hash password
$hashed_password = password_hash($password, PASSWORD_BCRYPT);

// Insert user
$stmt = $conn->prepare("
    INSERT INTO users (name, email, password, role, status, student_id, course, year_level, 
                       department, office_location, office_hours)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
");

$stmt->bind_param("sssssssssss", 
    $name, $email, $hashed_password, $role, $status, 
    $student_id, $course, $year_level, $department, $office_location, $office_hours
);

if ($stmt->execute()) {
    $new_user_id = $conn->insert_id;
    
    // Log action
    logAction($conn, $user_id, "Added new user: $name ($role)", 'users', $new_user_id);
    
    echo json_encode([
        'success' => true,
        'message' => 'User added successfully',
        'user_id' => $new_user_id
    ]);
} else {
    echo json_encode([
        'success' => false,
        'message' => 'Failed to add user: ' . $stmt->error
    ]);
}

$conn->close();
?>
