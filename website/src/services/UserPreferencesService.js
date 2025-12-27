// Mock service for user preferences that would connect to Neon Postgres in a real implementation
class UserPreferencesService {
  constructor() {
    // In a real implementation, this would connect to Neon Postgres
    // For now, we'll use localStorage as a mock database
    this.storageKey = 'userPreferences';
  }

  // Get user preferences
  async getUserPreferences(userId) {
    try {
      const preferences = localStorage.getItem(`${this.storageKey}_${userId}`);
      if (preferences) {
        return JSON.parse(preferences);
      }
      return this.getDefaultPreferences();
    } catch (error) {
      console.error('Error getting user preferences:', error);
      return this.getDefaultPreferences();
    }
  }

  // Save user preferences
  async saveUserPreferences(userId, preferences) {
    try {
      const existingPrefs = await this.getUserPreferences(userId);
      const updatedPrefs = { ...existingPrefs, ...preferences };

      localStorage.setItem(`${this.storageKey}_${userId}`, JSON.stringify(updatedPrefs));
      return updatedPrefs;
    } catch (error) {
      console.error('Error saving user preferences:', error);
      throw error;
    }
  }

  // Update specific preferences
  async updateUserPreferences(userId, updates) {
    try {
      const currentPrefs = await this.getUserPreferences(userId);
      const updatedPrefs = { ...currentPrefs, ...updates };

      localStorage.setItem(`${this.storageKey}_${userId}`, JSON.stringify(updatedPrefs));
      return updatedPrefs;
    } catch (error) {
      console.error('Error updating user preferences:', error);
      throw error;
    }
  }

  // Get default preferences
  getDefaultPreferences() {
    return {
      theme: 'system', // 'light', 'dark', or 'system'
      language: 'en', // 'en' or 'ur'
      readingSpeed: 'normal', // 'slow', 'normal', 'fast'
      fontSize: 'medium', // 'small', 'medium', 'large'
      notifications: {
        email: true,
        push: false,
        digest: true
      },
      privacy: {
        profilePublic: false,
        shareProgress: true
      }
    };
  }

  // Get all available preferences schema
  getPreferencesSchema() {
    return {
      theme: {
        type: 'string',
        options: ['light', 'dark', 'system'],
        default: 'system'
      },
      language: {
        type: 'string',
        options: ['en', 'ur'],
        default: 'en'
      },
      readingSpeed: {
        type: 'string',
        options: ['slow', 'normal', 'fast'],
        default: 'normal'
      },
      fontSize: {
        type: 'string',
        options: ['small', 'medium', 'large'],
        default: 'medium'
      },
      notifications: {
        type: 'object',
        properties: {
          email: { type: 'boolean', default: true },
          push: { type: 'boolean', default: false },
          digest: { type: 'boolean', default: true }
        }
      },
      privacy: {
        type: 'object',
        properties: {
          profilePublic: { type: 'boolean', default: false },
          shareProgress: { type: 'boolean', default: true }
        }
      }
    };
  }
}

export default new UserPreferencesService();