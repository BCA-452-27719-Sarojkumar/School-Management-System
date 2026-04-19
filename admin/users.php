<?php
require_once '../php/config.php';
requireRole('admin');
?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>User Management - Admin Dashboard</title>
    <link rel="stylesheet" href="../css/style.css">
    <style>
        .modal {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.5);
            z-index: 1000;
            align-items: center;
            justify-content: center;
        }
        .modal.active { display: flex; }
        .modal-content {
            background: white;
            padding: 2rem;
            border-radius: var(--radius-lg);
            max-width: 600px;
            width: 90%;
            max-height: 90vh;
            overflow-y: auto;
        }
        .form-group {
            margin-bottom: 1rem;
        }
        .form-group label {
            display: block;
            margin-bottom: 0.5rem;
            font-weight: 600;
        }
        .form-group input, .form-group select, .form-group textarea {
            width: 100%;
            padding: 0.75rem;
            border: 1px solid #ddd;
            border-radius: var(--radius-md);
        }
    </style>
</head>
<body>
    <div class="page-wrapper">
        <aside class="sidebar">
            <div class="sidebar-logo">
                <div class="logo-icon">OL</div>
                <div class="logo-text">Other Level's<span>Smart Schools</span></div>
            </div>
            <nav class="sidebar-nav">
                <div class="nav-section">
                    <div class="nav-section-title">Main</div>
                    <a href="dashboard.php" class="nav-item"><span class="nav-icon">📊</span><span>Dashboard</span></a>
                    <a href="users.php" class="nav-item active"><span class="nav-icon">👥</span><span>User Management</span></a>
                    <a href="buildings.php" class="nav-item"><span class="nav-icon">🏢</span><span>Buildings & Rooms</span></a>
                    <a href="departments.php" class="nav-item"><span class="nav-icon">🏛️</span><span>Departments</span></a>
                </div>
                <div class="nav-section">
                    <div class="nav-section-title">System</div>
                    <a href="audit_logs.php" class="nav-item"><span class="nav-icon">📋</span><span>Audit Logs</span></a>
                </div>
                <div class="nav-section">
                    <div class="nav-section-title">Account</div>
                    <a href="../php/logout.php" class="nav-item"><span class="nav-icon">🚪</span><span>Logout</span></a>
                </div>
            </nav>
        </aside>
        
        <main class="main-content">
            <header class="page-header">
                <div class="header-title">
                    <h1>User Management</h1>
                    <p class="page-subtitle">Manage system users and accounts</p>
                </div>
                <div class="header-actions">
                    <button class="btn btn-primary" onclick="openAddUserModal()">➕ Add New User</button>
                </div>
            </header>
            
            <div class="content-card">
                <div class="card-header" style="display: flex; gap: 1rem; flex-wrap: wrap;">
                    <select id="roleFilter" onchange="loadUsers()" style="padding: 0.5rem; border-radius: var(--radius-md); border: 1px solid #ddd;">
                        <option value="">All Roles</option>
                        <option value="student">Students</option>
                        <option value="teacher">Teachers</option>
                        <option value="registrar">Registrars</option>
                        <option value="admin">Admins</option>
                    </select>
                    <select id="statusFilter" onchange="loadUsers()" style="padding: 0.5rem; border-radius: var(--radius-md); border: 1px solid #ddd;">
                        <option value="">All Status</option>
                        <option value="active">Active</option>
                        <option value="pending">Pending</option>
                        <option value="approved">Approved</option>
                        <option value="rejected">Rejected</option>
                    </select>
                    <input type="text" id="searchInput" placeholder="Search users..." onkeyup="loadUsers()" style="padding: 0.5rem; border-radius: var(--radius-md); border: 1px solid #ddd; flex: 1; min-width: 200px;">
                </div>
                <div id="usersTable">Loading...</div>
            </div>
        </main>
    </div>

    <!-- Add/Edit User Modal -->
    <div id="userModal" class="modal">
        <div class="modal-content">
            <h2 id="modalTitle">Add New User</h2>
            <form id="userForm" onsubmit="saveUser(event)">
                <input type="hidden" id="userId">
                <div class="form-group">
                    <label>Name *</label>
                    <input type="text" id="userName" required>
                </div>
                <div class="form-group">
                    <label>Email *</label>
                    <input type="email" id="userEmail" required>
                </div>
                <div class="form-group">
                    <label>Password * <small>(Leave empty to keep current password when editing)</small></label>
                    <input type="password" id="userPassword">
                </div>
                <div class="form-group">
                    <label>Role *</label>
                    <select id="userRole" required onchange="toggleRoleFields()">
                        <option value="">Select Role</option>
                        <option value="student">Student</option>
                        <option value="teacher">Teacher</option>
                        <option value="registrar">Registrar</option>
                        <option value="admin">Admin</option>
                    </select>
                </div>
                <div class="form-group">
                    <label>Status</label>
                    <select id="userStatus">
                        <option value="active">Active</option>
                        <option value="pending">Pending</option>
                        <option value="approved">Approved</option>
                    </select>
                </div>
                <div id="studentFields" style="display: none;">
                    <div class="form-group">
                        <label>Student ID</label>
                        <input type="text" id="studentId">
                    </div>
                    <div class="form-group">
                        <label>Course</label>
                        <input type="text" id="course">
                    </div>
                    <div class="form-group">
                        <label>Year Level</label>
                        <input type="text" id="yearLevel">
                    </div>
                </div>
                <div id="teacherFields" style="display: none;">
                    <div class="form-group">
                        <label>Department</label>
                        <input type="text" id="department">
                    </div>
                    <div class="form-group">
                        <label>Office Location</label>
                        <input type="text" id="officeLocation">
                    </div>
                    <div class="form-group">
                        <label>Office Hours</label>
                        <input type="text" id="officeHours">
                    </div>
                </div>
                <div style="display: flex; gap: 1rem; margin-top: 1.5rem;">
                    <button type="submit" class="btn btn-primary" style="flex: 1;">Save</button>
                    <button type="button" class="btn" onclick="closeModal()" style="flex: 1;">Cancel</button>
                </div>
            </form>
        </div>
    </div>

    <script>
        function toggleRoleFields() {
            const role = document.getElementById('userRole').value;
            document.getElementById('studentFields').style.display = role === 'student' ? 'block' : 'none';
            document.getElementById('teacherFields').style.display = (role === 'teacher' || role === 'registrar') ? 'block' : 'none';
        }

        async function loadUsers() {
            const role = document.getElementById('roleFilter').value;
            const status = document.getElementById('statusFilter').value;
            const search = document.getElementById('searchInput').value;
            
            const params = new URLSearchParams();
            if (role) params.append('role', role);
            if (status) params.append('status', status);
            if (search) params.append('search', search);
            
            const response = await fetch(`../php/api/admin/get_users.php?${params}`);
            const data = await response.json();
            
            if (data.success) {
                let html = '<table class="data-table"><thead><tr><th>Name</th><th>Email</th><th>Role</th><th>Status</th><th>Created</th><th>Actions</th></tr></thead><tbody>';
                data.users.forEach(user => {
                    html += `<tr>
                        <td>${user.name}</td>
                        <td>${user.email}</td>
                        <td><span class="status-badge">${user.role}</span></td>
                        <td><span class="status-badge status-${user.status}">${user.status}</span></td>
                        <td>${user.created_date}</td>
                        <td>
                            <button class="btn btn-sm" onclick='editUser(${JSON.stringify(user)})'>Edit</button>
                            <button class="btn btn-sm" onclick="deleteUser(${user.id}, '${user.name}')" style="background: var(--status-rejected);">Delete</button>
                        </td>
                    </tr>`;
                });
                html += '</tbody></table>';
                document.getElementById('usersTable').innerHTML = html;
            }
        }

        function openAddUserModal() {
            document.getElementById('modalTitle').textContent = 'Add New User';
            document.getElementById('userForm').reset();
            document.getElementById('userId').value = '';
            document.getElementById('userPassword').required = true;
            document.getElementById('userModal').classList.add('active');
        }

        function editUser(user) {
            document.getElementById('modalTitle').textContent = 'Edit User';
            document.getElementById('userId').value = user.id;
            document.getElementById('userName').value = user.name;
            document.getElementById('userEmail').value = user.email;
            document.getElementById('userPassword').required = false;
            document.getElementById('userPassword').value = '';
            document.getElementById('userRole').value = user.role;
            document.getElementById('userStatus').value = user.status;
            document.getElementById('studentId').value = user.student_id || '';
            document.getElementById('course').value = user.course || '';
            document.getElementById('yearLevel').value = user.year_level || '';
            document.getElementById('department').value = user.department || '';
            document.getElementById('officeLocation').value = user.office_location || '';
            document.getElementById('officeHours').value = user.office_hours || '';
            toggleRoleFields();
            document.getElementById('userModal').classList.add('active');
        }

        function closeModal() {
            document.getElementById('userModal').classList.remove('active');
        }

        async function saveUser(e) {
            e.preventDefault();
            const userId = document.getElementById('userId').value;
            const data = {
                name: document.getElementById('userName').value,
                email: document.getElementById('userEmail').value,
                role: document.getElementById('userRole').value,
                status: document.getElementById('userStatus').value,
                student_id: document.getElementById('studentId').value,
                course: document.getElementById('course').value,
                year_level: document.getElementById('yearLevel').value,
                department: document.getElementById('department').value,
                office_location: document.getElementById('officeLocation').value,
                office_hours: document.getElementById('officeHours').value
            };
            
            const password = document.getElementById('userPassword').value;
            if (password) data.password = password;
            
            if (userId) data.user_id = userId;
            
            const url = userId ? '../php/api/admin/update_user.php' : '../php/api/admin/add_user.php';
            const response = await fetch(url, {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify(data)
            });
            
            const result = await response.json();
            if (result.success) {
                alert(result.message);
                closeModal();
                loadUsers();
            } else {
                alert('Error: ' + result.message);
            }
        }

        async function deleteUser(userId, userName) {
            if (!confirm(`Are you sure you want to delete ${userName}?`)) return;
            
            const response = await fetch('../php/api/admin/delete_user.php', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({user_id: userId})
            });
            
            const result = await response.json();
            if (result.success) {
                alert(result.message);
                loadUsers();
            } else {
                alert('Error: ' + result.message);
            }
        }

        loadUsers();
    </script>
</body>
</html>
