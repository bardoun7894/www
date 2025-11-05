/**
 * UI Component Type Definitions
 */

import { ReactNode } from 'react';

// Glass component variants
export type GlassVariant = 'default' | 'subtle' | 'elevated' | 'frosted' | 'refraction' | 'depth';

// Button variants
export type ButtonVariant = 'default' | 'glass' | 'depth' | 'gradient';
export type ButtonSize = 'sm' | 'md' | 'lg' | 'xl';

// Glass Button Props
export interface GlassButtonProps {
  children: ReactNode;
  onClick?: () => void;
  variant?: ButtonVariant;
  size?: ButtonSize;
  disabled?: boolean;
  className?: string;
  type?: 'button' | 'submit' | 'reset';
  icon?: ReactNode;
  iconPosition?: 'left' | 'right';
  loading?: boolean;
}

// Glass Card Props
export interface GlassCardProps {
  children: ReactNode;
  variant?: GlassVariant;
  className?: string;
  padding?: 'none' | 'sm' | 'md' | 'lg';
  onClick?: () => void;
  hoverable?: boolean;
}

// Glass Input Props
export interface GlassInputProps {
  value: string;
  onChange: (value: string) => void;
  placeholder?: string;
  type?: 'text' | 'email' | 'password' | 'number' | 'tel';
  disabled?: boolean;
  className?: string;
  icon?: ReactNode;
  iconPosition?: 'left' | 'right';
  error?: string;
  glow?: boolean;
}

// Glass Modal Props
export interface GlassModalProps {
  isOpen: boolean;
  onClose: () => void;
  children: ReactNode;
  title?: string;
  className?: string;
  size?: 'sm' | 'md' | 'lg' | 'xl' | 'full';
  closeOnBackdrop?: boolean;
  showCloseButton?: boolean;
}

// Animated Icon Props
export interface AnimatedIconProps {
  name: string;
  size?: number;
  className?: string;
  animate?: boolean;
  onClick?: () => void;
}

// Animated Background Props
export interface AnimatedBackgroundProps {
  variant?: 'gradient' | 'orbs' | 'waves';
  intensity?: 'subtle' | 'normal' | 'intense';
}

// Loading state
export interface LoadingState {
  isLoading: boolean;
  message?: string;
}

// Toast notification
export type ToastType = 'success' | 'error' | 'warning' | 'info';

export interface Toast {
  id: string;
  type: ToastType;
  message: string;
  duration?: number;
}
