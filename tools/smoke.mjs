#!/usr/bin/env node
const API_BASE = process.env.API_BASE || 'http://127.0.0.1:8118';
const ADMIN_USERNAME = process.env.SMOKE_ADMIN_USERNAME || process.env.SMOKE_ADMIN_PHONE || process.env.DEFAULT_ADMIN_USERNAME || 'admin';
const ADMIN_PASSWORD = process.env.SMOKE_ADMIN_PASSWORD || process.env.DEFAULT_ADMIN_PASSWORD || 'ChangeAdmin123';
const TEST_USERNAME = process.env.SMOKE_TEST_USERNAME || process.env.SMOKE_TEST_PHONE || process.env.DEFAULT_MEMBER_USERNAME || 'member';
const TEST_PASSWORD = process.env.SMOKE_TEST_PASSWORD || process.env.DEFAULT_MEMBER_PASSWORD || 'ChangeMember123';

function log(message) {
  console.log(`[smoke] ${message}`);
}

function exitWithError(message) {
  console.error(`[smoke] ❌ ${message}`);
  process.exit(1);
}

async function request(path, options = {}) {
  const url = `${API_BASE}${path}`;
  const response = await fetch(url, {
    headers: {
      'content-type': 'application/json',
      ...(options.token ? { Authorization: `Bearer ${options.token}` } : {})
    },
    method: options.method || 'GET',
    body: options.body ? JSON.stringify(options.body) : undefined
  });

  const text = await response.text();
  let payload = null;
  try {
    payload = text ? JSON.parse(text) : null;
  } catch {
    payload = text;
  }

  if (!response.ok || !payload || payload.ok === false) {
    const message = payload && typeof payload === 'object'
      ? payload.message || payload.error || JSON.stringify(payload)
      : text;
    throw new Error(`HTTP ${response.status} ${response.statusText} ${message || ''}`.trim());
  }

  return payload.data;
}

async function main() {
  log('start smoke check');

  const health = await request('/api/health').catch((error) => {
    throw new Error(`health check failed: ${error.message}`);
  });
  if (!health || health.service !== 'kanzhong-dui-api') {
    exitWithError('health response invalid');
  }
  log(`health ok: ${health.database}`);

  const adminLogin = await request('/api/auth/login-or-register', {
    method: 'POST',
    body: { username: ADMIN_USERNAME, phone: ADMIN_USERNAME, password: ADMIN_PASSWORD }
  }).catch((error) => {
    throw new Error(`admin login failed: ${error.message}`);
  });

  const token = adminLogin?.token;
  if (!token) {
    exitWithError('no admin token returned');
  }

  const teams = await request('/api/admin/teams', { token }).catch((error) => {
    throw new Error(`admin teams failed: ${error.message}`);
  });
  if (!Array.isArray(teams)) {
    exitWithError('admin teams response invalid');
  }
  log(`admin teams: ${teams.length} items`);

  const products = await request('/api/admin/products', { token }).catch((error) => {
    throw new Error(`admin products failed: ${error.message}`);
  });
  if (!Array.isArray(products)) {
    exitWithError('admin products response invalid');
  }
  log(`admin products: ${products.length} items`);

  const souvenirs = await request('/api/admin/souvenirs', { token }).catch((error) => {
    throw new Error(`admin souvenirs failed: ${error.message}`);
  });
  if (!Array.isArray(souvenirs)) {
    exitWithError('admin souvenirs response invalid');
  }
  log(`admin souvenirs: ${souvenirs.length} items`);

  const inviteCodes = await request('/api/admin/invite-codes', { token }).catch((error) => {
    throw new Error(`admin invite codes failed: ${error.message}`);
  });
  if (!Array.isArray(inviteCodes)) {
    exitWithError('admin invite code response invalid');
  }
  log(`admin invite codes: ${inviteCodes.length} items`);

  const users = await request('/api/admin/users', { token }).catch((error) => {
    throw new Error(`admin users failed: ${error.message}`);
  });
  if (!Array.isArray(users)) {
    exitWithError('admin users response invalid');
  }
  log(`admin users: ${users.length} items`);

  const registerData = await request('/api/auth/login-or-register', {
    method: 'POST',
    body: {
      username: TEST_USERNAME,
      phone: TEST_USERNAME,
      password: TEST_PASSWORD,
      nickname: 'Smoke User',
      inviteCode: 'MEMBER2026'
    }
  }).catch(() => null);

  let testToken = '';
  if (registerData?.token) {
    testToken = registerData.token;
  } else {
    const loginData = await request('/api/auth/login-or-register', {
      method: 'POST',
      body: { username: TEST_USERNAME, phone: TEST_USERNAME, password: TEST_PASSWORD }
    }).catch((error) => {
      throw new Error(`test user login failed: ${error.message}`);
    });
    testToken = loginData?.token || '';
  }

  if (!testToken) {
    exitWithError('test user token missing');
  }

  const bootstrap = await request('/api/bootstrap', { token: testToken }).catch((error) => {
    throw new Error(`bootstrap failed: ${error.message}`);
  });
  if (!bootstrap || !bootstrap.user) {
    exitWithError('bootstrap response invalid');
  }
  log(`bootstrap ok for user #${bootstrap.user.id}`);

  log('smoke check passed');
}

main().catch((error) => {
  console.error(`[smoke] ${error.message}`);
  process.exit(1);
});
