'use client';

import { motion } from 'framer-motion';
import { GlassButtonProps } from '@/types/ui.types';
import { cn } from '@/lib/utils';
import { Loader2 } from 'lucide-react';

const sizeClasses = {
  sm: 'px-3 py-2 text-sm',
  md: 'px-4 py-3 text-base',
  lg: 'px-6 py-4 text-lg',
  xl: 'px-8 py-6 text-xl',
};

const variantClasses = {
  default: 'galileo-btn',
  glass: 'galileo-glass hover:galileo-glass-hover',
  depth: 'galileo-btn-depth',
  gradient: 'bg-gradient-to-r from-blue-500 to-purple-600 hover:from-blue-600 hover:to-purple-700 text-white',
};

export function GlassButton({
  children,
  onClick,
  variant = 'depth',
  size = 'md',
  disabled = false,
  className,
  type = 'button',
  icon,
  iconPosition = 'left',
  loading = false,
}: GlassButtonProps) {
  const isDisabled = disabled || loading;

  return (
    <motion.button
      type={type}
      onClick={onClick}
      disabled={isDisabled}
      className={cn(
        'relative overflow-hidden transition-all duration-300 ease-out',
        'flex items-center justify-center gap-2',
        'font-medium rounded-2xl',
        'focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500',
        'disabled:opacity-50 disabled:cursor-not-allowed',
        variantClasses[variant],
        sizeClasses[size],
        className
      )}
      whileHover={!isDisabled ? { scale: 1.02 } : {}}
      whileTap={!isDisabled ? { scale: 0.98 } : {}}
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
    >
      {loading && (
        <Loader2 className="w-4 h-4 animate-spin" />
      )}

      {!loading && icon && iconPosition === 'left' && icon}

      <span>{children}</span>

      {!loading && icon && iconPosition === 'right' && icon}

      {/* Shimmer effect on hover */}
      <motion.div
        className="absolute inset-0 -translate-x-full"
        style={{
          background: 'linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.2), transparent)',
        }}
        whileHover={!isDisabled ? {
          translateX: '200%',
          transition: { duration: 0.6 }
        } : {}}
      />
    </motion.button>
  );
}
