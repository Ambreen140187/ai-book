// api/auth/register.js
export default async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ message: 'Method not allowed' });
  }

  const { email, password, name } = req.body;

  // In a real implementation, you would connect to your database here
  // For now, we'll return a mock response
  try {
    // This is a mock implementation - in reality, you'd connect to a database
    const user = {
      id: '1',
      email,
      name,
      createdAt: new Date().toISOString()
    };

    // Generate a mock token
    const token = `mock_token_for_${email}`;

    res.status(201).json({
      token,
      user: {
        id: user.id,
        email: user.email,
        name: user.name
      }
    });
  } catch (error) {
    res.status(500).json({ message: 'Server error' });
  }
}