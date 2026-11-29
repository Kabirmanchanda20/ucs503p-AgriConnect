export function getPublicEnv() {
  const url = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:5001';
  return {
    NEXT_PUBLIC_API_BASE_URL: url,
  };
}

export const API_BASE_URL = getPublicEnv().NEXT_PUBLIC_API_BASE_URL.replace(
  /\/$/,
  '',
);
