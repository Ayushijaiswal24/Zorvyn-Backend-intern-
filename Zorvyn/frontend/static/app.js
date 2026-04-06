const loginForm = document.getElementById("login-form");
const registerForm = document.getElementById("register-form");
const authMessage = document.getElementById("auth-message");
const showRegisterButton = document.getElementById("show-register-button");
const showLoginButton = document.getElementById("show-login-button");
const loginSection = document.getElementById("login-section");
const dashboardSection = document.getElementById("dashboard-section");
const logoutButton = document.getElementById("logout-button");

// Navigation
const navDashboard = document.getElementById("nav-dashboard");
const navTransactions = document.getElementById("nav-transactions");
const navUsers = document.getElementById("nav-users");

// Content sections
const dashboardContent = document.getElementById("dashboard-content");
const transactionsContent = document.getElementById("transactions-content");
const usersContent = document.getElementById("users-content");

// Dashboard elements
const totalIncome = document.getElementById("total-income");
const totalExpense = document.getElementById("total-expense");
const netBalance = document.getElementById("net-balance");
const categoryTotalsBody = document.getElementById("category-totals");
const monthlyTrendsBody = document.getElementById("monthly-trends");
const recentActivityBody = document.getElementById("recent-activity");

// Transactions elements
const addTransactionButton = document.getElementById("add-transaction-button");
const transactionsTable = document.getElementById("transactions-table");
const transactionsList = document.getElementById("transactions-list");
const filterForm = document.getElementById("filter-form");
const clearFiltersButton = document.getElementById("clear-filters");

// Users elements
const addUserButton = document.getElementById("add-user-button");
const usersTable = document.getElementById("users-table");
const usersList = document.getElementById("users-list");

// Modals
const transactionModal = document.getElementById("transaction-modal");
const userModal = document.getElementById("user-modal");
const closeTransactionModal = document.getElementById("close-transaction-modal");
const closeUserModal = document.getElementById("close-user-modal");
const transactionForm = document.getElementById("transaction-form");
const userForm = document.getElementById("user-form");

const tokenStorageKey = "finance_dashboard_token";
let currentUser = null;
let currentFilters = {};

function getAuthToken() {
  return localStorage.getItem(tokenStorageKey);
}

function setAuthToken(token) {
  localStorage.setItem(tokenStorageKey, token);
}

function clearAuthToken() {
  localStorage.removeItem(tokenStorageKey);
}

function extractListData(data) {
  if (Array.isArray(data)) return data;
  if (data && Array.isArray(data.results)) return data.results;
  return [];
}

async function authenticateUser(email, password) {
  const response = await fetch("/api/token/", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ email, password }),
  });

  if (!response.ok) {
    const error = await response.json();
    throw new Error(error.detail || "Login failed. Please check your credentials.");
  }

  const data = await response.json();
  setAuthToken(data.access);
  return data;
}

async function fetchCurrentUser() {
  const token = getAuthToken();
  if (!token) return null;

  const response = await fetch("/api/users/me/", {
    headers: {
      "Authorization": `Bearer ${token}`,
      "Content-Type": "application/json",
    },
  });

  if (!response.ok) {
    clearAuthToken();
    showLogin("Authentication failed. Please login again.");
    return null;
  }

  const data = await response.json();
  currentUser = data;
  updateRoleUI();
  return data;
}

function isAdmin() {
  return currentUser && currentUser.role === "ADMIN";
}

function canManageTransactions() {
  return currentUser && currentUser.role === "ADMIN";
}

function updateRoleUI() {
  const showUsersTab = isAdmin();
  const showTransactionActions = canManageTransactions();

  navUsers.style.display = showUsersTab ? "inline-block" : "none";
  addUserButton.style.display = showUsersTab ? "inline-flex" : "none";
  addTransactionButton.style.display = showTransactionActions ? "inline-flex" : "none";
}

async function fetchDashboard() {
  const token = getAuthToken();
  if (!token) {
    showLogin();
    return;
  }

  const response = await fetch("/api/dashboard/summary/", {
    headers: {
      "Authorization": `Bearer ${token}`,
      "Content-Type": "application/json",
    },
  });

  if (response.ok) {
    const data = await response.json();
    renderDashboard(data);
    showDashboard();
  } else {
    clearAuthToken();
    showLogin(`Authentication failed. Please login again.`);
  }
}

function renderDashboard(data) {
  totalIncome.textContent = Number(data.total_income).toFixed(2);
  totalExpense.textContent = Number(data.total_expense).toFixed(2);
  netBalance.textContent = Number(data.net_balance).toFixed(2);

  categoryTotalsBody.innerHTML = "";
  data.category_totals.forEach(item => {
    const row = document.createElement("tr");
    row.innerHTML = `<td>${item.category}</td><td>${item.type}</td><td>${Number(item.total).toFixed(2)}</td>`;
    categoryTotalsBody.appendChild(row);
  });

  monthlyTrendsBody.innerHTML = "";
  data.monthly_trends.forEach(item => {
    const row = document.createElement("tr");
    row.innerHTML = `<td>${item.month}</td><td>${item.type}</td><td>${Number(item.total).toFixed(2)}</td>`;
    monthlyTrendsBody.appendChild(row);
  });

  recentActivityBody.innerHTML = "";
  data.recent_activity.forEach(item => {
    const row = document.createElement("tr");
    row.innerHTML = `<td>${item.date}</td><td>${item.type}</td><td>${item.category}</td><td>${Number(item.amount).toFixed(2)}</td><td>${item.notes || "-"}</td>`;
    recentActivityBody.appendChild(row);
  });
}

function showDashboard() {
  loginSection.hidden = true;
  dashboardSection.hidden = false;
  authMessage.textContent = "";
  registerForm.hidden = true;
  showRegisterButton.hidden = false;
  document.getElementById("register-login-toggle").hidden = true;
  // Removed showSection("dashboard") to prevent infinite loop
}

function showLogin(message = "") {
  loginSection.hidden = false;
  dashboardSection.hidden = true;
  registerForm.hidden = true;
  showRegisterButton.hidden = false;
  document.getElementById("register-login-toggle").hidden = true;
  authMessage.textContent = message;
}

function showRegister(message = "") {
  loginSection.hidden = false;
  dashboardSection.hidden = true;
  registerForm.hidden = false;
  showRegisterButton.hidden = true;
  document.getElementById("register-login-toggle").hidden = false;
  authMessage.textContent = message;
}

function showSection(section) {
  dashboardContent.hidden = section !== "dashboard";
  transactionsContent.hidden = section !== "transactions";
  usersContent.hidden = section !== "users";

  navDashboard.classList.toggle("active", section === "dashboard");
  navTransactions.classList.toggle("active", section === "transactions");
  navUsers.classList.toggle("active", section === "users");

  if (section === "dashboard") {
    fetchDashboard();
  } else if (section === "transactions") {
    fetchTransactions();
  } else if (section === "users") {
    if (currentUser && currentUser.role === "ADMIN") {
      fetchUsers();
    } else {
      console.log("Redirecting to dashboard because not admin");
      showSection("dashboard");
    }
  }
}

// Transaction functions
async function fetchTransactions() {
  const token = getAuthToken();
  if (!token) return;

  let url = "/api/transactions/";
  const params = new URLSearchParams();

  if (currentFilters.start_date) params.append("start_date", currentFilters.start_date);
  if (currentFilters.end_date) params.append("end_date", currentFilters.end_date);
  if (currentFilters.category) params.append("category", currentFilters.category);
  if (currentFilters.type) params.append("type", currentFilters.type);

  if (params.toString()) {
    url += "?" + params.toString();
  }

  const response = await fetch(url, {
    headers: {
      "Authorization": `Bearer ${token}`,
      "Content-Type": "application/json",
    },
  });

  if (response.ok) {
    const data = await response.json();
    renderTransactions(extractListData(data));
  } else {
    console.error("Failed to fetch transactions");
  }
}

function renderTransactions(transactions) {
  const showTransactionActions = canManageTransactions();
  transactionsList.innerHTML = "";

  if (!transactions || transactions.length === 0) {
    const emptyRow = document.createElement("tr");
    emptyRow.innerHTML = `<td colspan="6" class="empty-row">No transactions found.</td>`;
    transactionsList.appendChild(emptyRow);
    return;
  }

  transactions.forEach(transaction => {
    const row = document.createElement("tr");
    row.innerHTML = `
      <td>${transaction.date}</td>
      <td>${transaction.type}</td>
      <td>${transaction.category}</td>
      <td>${Number(transaction.amount).toFixed(2)}</td>
      <td>${transaction.notes || "-"}</td>
      <td>
        ${showTransactionActions ? `
          <button type="button" onclick="editTransaction(${transaction.id})">Edit</button>
          <button type="button" onclick="deleteTransaction(${transaction.id})" class="secondary">Delete</button>
        ` : "-"}
      </td>
    `;
    transactionsList.appendChild(row);
  });
}

async function editTransaction(id) {
  if (!isAdmin()) {
    alert("You do not have permission to edit this transaction.");
    return;
  }

  const token = getAuthToken();
  const response = await fetch(`/api/transactions/${id}/`, {
    headers: {
      "Authorization": `Bearer ${token}`,
      "Content-Type": "application/json",
    },
  });

  if (response.ok) {
    const transaction = await response.json();
    openTransactionModal(transaction);
  }
}

async function deleteTransaction(id) {
  if (!isAdmin()) {
    alert("You do not have permission to delete this transaction.");
    return;
  }

  if (!confirm("Are you sure you want to delete this transaction?")) return;

  const token = getAuthToken();
  const response = await fetch(`/api/transactions/${id}/`, {
    method: "DELETE",
    headers: {
      "Authorization": `Bearer ${token}`,
      "Content-Type": "application/json",
    },
  });

  if (response.ok) {
    fetchTransactions();
  } else {
    alert("Failed to delete transaction");
  }
}

function openTransactionModal(transaction = null) {
  const form = transactionForm;
  const title = document.getElementById("transaction-modal-title");

  if (transaction) {
    title.textContent = "Edit Transaction";
    document.getElementById("transaction-amount").value = transaction.amount;
    document.getElementById("transaction-type").value = transaction.type;
    document.getElementById("transaction-category").value = transaction.category;
    document.getElementById("transaction-date").value = transaction.date;
    document.getElementById("transaction-notes").value = transaction.notes || "";
    form.dataset.id = transaction.id;
  } else {
    title.textContent = "Add Transaction";
    form.reset();
    delete form.dataset.id;
  }

  transactionModal.hidden = false;
}

// User functions
async function fetchUsers() {
  if (!isAdmin()) {
    console.error("User does not have permission to fetch users.");
    return;
  }

  const token = getAuthToken();
  if (!token) return;

  const response = await fetch("/api/users/", {
    headers: {
      "Authorization": `Bearer ${token}`,
      "Content-Type": "application/json",
    },
  });

  if (response.ok) {
    const data = await response.json();
    renderUsers(extractListData(data));
  } else {
    const error = await response.json().catch(() => null);
    console.error("Failed to fetch users", response.status, error);
  }
}

function renderUsers(users) {
  usersList.innerHTML = "";

  if (!users || users.length === 0) {
    const emptyRow = document.createElement("tr");
    emptyRow.innerHTML = `<td colspan="6" class="empty-row">No users found.</td>`;
    usersList.appendChild(emptyRow);
    return;
  }

  users.forEach(user => {
    const row = document.createElement("tr");
    row.innerHTML = `
      <td>${user.email}</td>
      <td>${user.name}</td>
      <td>${user.role}</td>
      <td>${user.is_active ? "Yes" : "No"}</td>
      <td>${new Date(user.created_at).toLocaleDateString()}</td>
      <td>
        <button onclick="editUser(${user.id})">Edit</button>
        <button onclick="deleteUser(${user.id})" class="secondary">Delete</button>
      </td>
    `;
    usersList.appendChild(row);
  });
}

async function editUser(id) {
  if (!isAdmin()) {
    alert("You do not have permission to edit users.");
    return;
  }

  const token = getAuthToken();
  const response = await fetch(`/api/users/${id}/`, {
    headers: {
      "Authorization": `Bearer ${token}`,
      "Content-Type": "application/json",
    },
  });

  if (response.ok) {
    const user = await response.json();
    openUserModal(user);
  } else {
    alert("Failed to load user for editing.");
  }
}

async function deleteUser(id) {
  if (!isAdmin()) {
    alert("You do not have permission to delete users.");
    return;
  }

  if (!confirm("Are you sure you want to delete this user?")) return;

  const token = getAuthToken();
  const response = await fetch(`/api/users/${id}/`, {
    method: "DELETE",
    headers: {
      "Authorization": `Bearer ${token}`,
      "Content-Type": "application/json",
    },
  });

  if (response.ok) {
    fetchUsers();
  } else {
    alert("Failed to delete user");
  }
}

function openUserModal(user = null) {
  const form = userForm;
  const title = document.getElementById("user-modal-title");

  if (user) {
    title.textContent = "Edit User";
    document.getElementById("user-name").value = user.name;
    document.getElementById("user-email").value = user.email;
    document.getElementById("user-password").value = ""; // Don't show password
    document.getElementById("user-role").value = user.role;
    document.getElementById("user-active").checked = user.is_active;
    form.dataset.id = user.id;
  } else {
    title.textContent = "Add User";
    form.reset();
    document.getElementById("user-active").checked = true;
    delete form.dataset.id;
  }

  userModal.hidden = false;
}

// Event listeners
loginForm.addEventListener("submit", async event => {
  event.preventDefault();
  const email = document.getElementById("email").value.trim();
  const password = document.getElementById("password").value;

  try {
    await authenticateUser(email, password);
    await fetchCurrentUser();
    await fetchDashboard();
  } catch (err) {
    showLogin(err.message);
  }
});

registerForm.addEventListener("submit", async event => {
  event.preventDefault();
  const name = document.getElementById("register-name").value.trim();
  const email = document.getElementById("register-email").value.trim();
  const password = document.getElementById("register-password").value;

  const response = await fetch("/api/register/", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ name, email, password }),
  });

  if (response.ok) {
    registerForm.reset();
    try {
      await authenticateUser(email, password);
      await fetchCurrentUser();
      await fetchDashboard();
    } catch (err) {
      showLogin("Registration successful. Please sign in.");
    }
  } else {
    const error = await response.json();
    const message = error.email?.[0] || error.password?.[0] || error.name?.[0] || "Registration failed.";
    showRegister(message);
  }
});

showRegisterButton.addEventListener("click", () => showRegister());
showLoginButton.addEventListener("click", () => showLogin());

// Navigation
navDashboard.addEventListener("click", () => showSection("dashboard"));
navTransactions.addEventListener("click", () => showSection("transactions"));
navUsers.addEventListener("click", () => showSection("users"));

// Transaction events
addTransactionButton.addEventListener("click", () => openTransactionModal());
closeTransactionModal.addEventListener("click", () => transactionModal.hidden = true);
transactionModal.addEventListener("click", (e) => {
  if (e.target === transactionModal) transactionModal.hidden = true;
});

transactionForm.addEventListener("submit", async event => {
  event.preventDefault();
  const token = getAuthToken();

  const data = {
    amount: parseFloat(document.getElementById("transaction-amount").value),
    type: document.getElementById("transaction-type").value,
    category: document.getElementById("transaction-category").value,
    date: document.getElementById("transaction-date").value,
    notes: document.getElementById("transaction-notes").value,
  };

  const id = transactionForm.dataset.id;
  const method = id ? "PUT" : "POST";
  const url = id ? `/api/transactions/${id}/` : "/api/transactions/";

  const response = await fetch(url, {
    method,
    headers: {
      "Authorization": `Bearer ${token}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  });

  if (response.ok) {
    transactionModal.hidden = true;
    fetchTransactions();
  } else {
    alert("Failed to save transaction");
  }
});

// User events
addUserButton.addEventListener("click", () => {
  if (isAdmin()) {
    openUserModal();
  }
});
closeUserModal.addEventListener("click", () => {
  userModal.hidden = true;
});
userModal.addEventListener("click", (e) => {
  if (e.target === userModal) {
    userModal.hidden = true;
  }
});

userForm.addEventListener("submit", async event => {
  event.preventDefault();
  if (!isAdmin()) {
    alert("You do not have permission to save users.");
    return;
  }

  const token = getAuthToken();

  const data = {
    name: document.getElementById("user-name").value,
    email: document.getElementById("user-email").value,
    role: document.getElementById("user-role").value,
    is_active: document.getElementById("user-active").checked,
  };

  const password = document.getElementById("user-password").value;
  if (password) {
    data.password = password;
  }

  const id = userForm.dataset.id;
  const method = id ? "PUT" : "POST";
  const url = id ? `/api/users/${id}/` : "/api/users/";

  const response = await fetch(url, {
    method,
    headers: {
      "Authorization": `Bearer ${token}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  });

  if (response.ok) {
    userModal.hidden = true;
    fetchUsers();
  } else {
    const error = await response.json().catch(() => null);
    alert(`Failed to save user${error ? ': ' + JSON.stringify(error) : ''}`);
  }
});

// Filter events
filterForm.addEventListener("submit", event => {
  event.preventDefault();
  currentFilters = {
    start_date: document.getElementById("start-date").value,
    end_date: document.getElementById("end-date").value,
    category: document.getElementById("filter-category").value,
    type: document.getElementById("filter-type").value,
  };
  fetchTransactions();
});

clearFiltersButton.addEventListener("click", () => {
  filterForm.reset();
  currentFilters = {};
  fetchTransactions();
});

logoutButton.addEventListener("click", () => {
  clearAuthToken();
  showLogin("Logged out successfully.");
});

// Initialize
async function initializeApp() {
  const token = getAuthToken();
  if (token) {
    await fetchCurrentUser();
    await fetchDashboard();
  } else {
    showLogin();
  }
}

initializeApp();
