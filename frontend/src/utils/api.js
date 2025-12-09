/**
 * Get backend URL for API calls
 * In production: uses hardcoded production URL
 * In development: uses localhost or env variable
 */
export const getBackendURL = () => {
  // Check if we're in production (not localhost)
  const isProduction = window.location.hostname !== 'localhost' && 
                       window.location.hostname !== '127.0.0.1';
  
  if (isProduction) {
    // Use env variable or fall back to current origin (for flexible deployment)
    return process.env.REACT_APP_BACKEND_URL || window.location.origin;
  }
  
  // In development, use env variable or empty string (relative URLs)
  return process.env.REACT_APP_BACKEND_URL || '';
};

export const API_BASE_URL = getBackendURL();
export const API = API_BASE_URL ? `${API_BASE_URL}/api` : '/api';
