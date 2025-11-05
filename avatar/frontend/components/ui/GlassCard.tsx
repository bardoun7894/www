'use client';

import { motion } from 'framer-motion';
import { GlassCardProps } from '@/types/ui.types';
import { cn } from '@/lib/utils';

const variantClasses = {
  default: 'galileo-glass',
  subtle: 'galileo-glass-subtle',
  elevated: 'galileo-glass-elevated',
  frosted: 'galileo-glass-frosted',
  refraction: 'galileo-glass-refraction',
  depth: 'galileo-glass-depth',
};

const paddingClasses = {
  none: '',
  sm: 'p-4',
  md: 'p-6',
  lg: 'p-8',
};

export function GlassCard({
  children,
  variant = 'default',
  className,
  padding = 'md',
  onClick,
  hoverable = false,
}: GlassCardProps) {
  const Component = onClick || hoverable ? motion.div : 'div';

  const motionProps = onClick || hoverable ? {
    whileHover: { scale: 1.02, y: -2 },
    whileTap: onClick ? { scale: 0.98 } : {},
    initial: { opacity: 0, y: 20 },
    animate: { opacity: 1, y: 0 },
    transition: { duration: 0.3 },
  } : {};

  return (
    <Component
      onClick={onClick}
      className={cn(
        'relative overflow-hidden transition-all duration-300',
        variantClasses[variant],
        paddingClasses[padding],
        onClick && 'cursor-pointer',
        hoverable && 'hover:shadow-xl',
        className
      )}
      {...motionProps}
    >
      {children}
    </Component>
  );
}
