// api/auth/profile.js
export default function handler(req, res) {
  // In a real implementation, you would verify the token and fetch user data
  // For now, we'll return a mock response if a token is provided
  const token = req.headers['authorization']?.replace('Bearer ', '');

  if (!token) {
    return res.status(401).json({ message: 'No token provided' });
  }

  // Mock user data
  const user = {
    id: '1',
    email: 'test@example.com',
    name: 'Test User',
    createdAt: new Date().toISOString()
  };

  res.status(200).json({
    user: {
      id: user.id,
      email: user.email,
      name: user.name
    }
  });
}