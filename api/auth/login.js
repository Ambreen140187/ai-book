// api/auth/login.js
export default async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ message: 'Method not allowed' });
  }

  const { email, password } = req.body;

  // In a real implementation, you would validate credentials against your database
  // For now, we'll return a mock response for valid credentials
  if (email === 'test@example.com' && password) {
    const user = {
      id: '1',
      email,
      name: 'Test User',
      createdAt: new Date().toISOString()
    };

    // Generate a mock token
    const token = `mock_token_for_${email}`;

    res.status(200).json({
      token,
      user: {
        id: user.id,
        email: user.email,
        name: user.name
      }
    });
  } else {
    res.status(400).json({ message: 'Invalid credentials' });
  }
}