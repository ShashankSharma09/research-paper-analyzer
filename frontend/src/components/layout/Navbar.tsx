import React from 'react';
import { LogOut, User } from 'lucide-react';
import { useDispatch, useSelector } from 'react-redux';
import { logout } from '@/store/slices/authSlice';
import { RootState } from '@/store';

export default function Navbar() {
  const dispatch = useDispatch();
  const auth = useSelector((state: RootState) => state.auth);

  return (
    <header className="flex h-14 items-center gap-4 border-b bg-muted/40 px-6 lg:h-[60px]">
      <div className="w-full flex-1">
        <h1 className="text-lg font-semibold md:text-2xl">Dashboard</h1>
      </div>
      <div className="flex items-center gap-4">
        <span className="text-sm text-muted-foreground capitalize">{auth.role}</span>
        <button className="rounded-full bg-secondary p-2">
          <User className="h-5 w-5" />
          <span className="sr-only">Toggle user menu</span>
        </button>
        <button 
          onClick={() => dispatch(logout())}
          className="rounded-full hover:bg-destructive/10 p-2 text-destructive"
        >
          <LogOut className="h-5 w-5" />
          <span className="sr-only">Logout</span>
        </button>
      </div>
    </header>
  );
}
