import { useState, useEffect } from 'react';
import { useAuth } from '../contexts/AuthContext';
import UserPreferencesService from '../services/UserPreferencesService';

function useUserPreferences() {
  const { user, isAuthenticated } = useAuth();
  const [preferences, setPreferences] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Load preferences when user changes
  useEffect(() => {
    const loadPreferences = async () => {
      if (!isAuthenticated || !user) {
        setPreferences(UserPreferencesService.getDefaultPreferences());
        setLoading(false);
        return;
      }

      try {
        setLoading(true);
        const userPrefs = await UserPreferencesService.getUserPreferences(user.id || user.email);
        setPreferences(userPrefs);
        setError(null);
      } catch (err) {
        console.error('Error loading preferences:', err);
        setError(err.message);
        setPreferences(UserPreferencesService.getDefaultPreferences());
      } finally {
        setLoading(false);
      }
    };

    loadPreferences();
  }, [user, isAuthenticated]);

  const updatePreferences = async (updates) => {
    if (!isAuthenticated || !user) {
      throw new Error('User must be authenticated to update preferences');
    }

    try {
      const updatedPrefs = await UserPreferencesService.updateUserPreferences(
        user.id || user.email,
        updates
      );
      setPreferences(updatedPrefs);
      return updatedPrefs;
    } catch (err) {
      setError(err.message);
      throw err;
    }
  };

  const updateLanguage = async (language) => {
    if (!isAuthenticated || !user) {
      // Update local language preference for non-authenticated users
      localStorage.setItem('preferredLanguage', language);
      return;
    }

    try {
      const updatedPrefs = await UserPreferencesService.updateUserPreferences(
        user.id || user.email,
        { language }
      );
      setPreferences(updatedPrefs);
      return updatedPrefs;
    } catch (err) {
      setError(err.message);
      throw err;
    }
  };

  const savePreferences = async (newPreferences) => {
    if (!isAuthenticated || !user) {
      throw new Error('User must be authenticated to save preferences');
    }

    try {
      const savedPrefs = await UserPreferencesService.saveUserPreferences(
        user.id || user.email,
        newPreferences
      );
      setPreferences(savedPrefs);
      return savedPrefs;
    } catch (err) {
      setError(err.message);
      throw err;
    }
  };

  return {
    preferences,
    loading,
    error,
    updatePreferences,
    savePreferences,
    updateLanguage,
    defaultPreferences: UserPreferencesService.getDefaultPreferences(),
    preferencesSchema: UserPreferencesService.getPreferencesSchema(),
    isAuthenticated
  };
}

export default useUserPreferences;