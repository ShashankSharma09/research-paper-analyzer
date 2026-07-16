import { useSelector } from 'react-redux';
import { RootState } from '@/store';

export const useAuth = () => {
  const { token, role, isAuthenticated } = useSelector(
    (state: RootState) => state.auth
  );

  return {
    token,
    role,
    isAuthenticated,
    isReviewer: role === 'reviewer',
    isResearcher: role === 'researcher',
  };
};
