'use client';

import { motion } from 'framer-motion';
import { GlassInputProps } from '@/types/ui.types';
import { cn } from '@/lib/utils';

export function GlassInput({
  value,
  onChange,
  placeholder,
  type = 'text',
  disabled = false,
  className,
  icon,
  iconPosition = 'left',
  error,
  glow = false,
}: GlassInputProps) {
  return (
    <div className="relative w-full">
      <div className="relative">
        {icon && iconPosition === 'left' && (
          <div className="absolute left-4 top-1/2 -translate-y-1/2 text-galileo-text-tertiary">
            {icon}
          </div>
        )}

        <motion.input
          type={type}
          value={value}
          onChange={(e) => onChange(e.target.value)}
          placeholder={placeholder}
          disabled={disabled}
          className={cn(
            'galileo-input',
            glow && 'galileo-input-glow',
            icon && iconPosition === 'left' && 'pl-12',
            icon && iconPosition === 'right' && 'pr-12',
            error && 'border-red-500 focus:border-red-500',
            disabled && 'opacity-50 cursor-not-allowed',
            className
          )}
          whileFocus={{ scale: 1.01 }}
          transition={{ duration: 0.2 }}
        />

        {icon && iconPosition === 'right' && (
          <div className="absolute right-4 top-1/2 -translate-y-1/2 text-galileo-text-tertiary">
            {icon}
          </div>
        )}
      </div>

      {error && (
        <motion.p
          initial={{ opacity: 0, y: -10 }}
          animate={{ opacity: 1, y: 0 }}
          className="mt-2 text-sm text-red-500"
        >
          {error}
        </motion.p>
      )}
    </div>
  );
}
