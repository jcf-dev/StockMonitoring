/**
 * @description get token form localStorage
 */
export const getToken = (key): string | null => {
  return window.localStorage.getItem(key);
};

/**
 * @description save token into localStorage
 * @param key: string
 * @param token: string
 */
export const saveToken = (key: string, token: string): void => {
  window.localStorage.setItem(key, token);
};

/**
 * @description remove token form localStorage
 */
export const destroyToken = (key: string): void => {
  window.localStorage.removeItem(key);
};

export default { getToken, saveToken, destroyToken };
