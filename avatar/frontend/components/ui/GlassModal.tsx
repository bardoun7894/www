'use client';

import { motion, AnimatePresence } from 'framer-motion';
import { GlassModalProps } from '@/types/ui.types';
import { cn } from '@/lib/utils';
import { X } from 'lucide-react';
import { useEffect } from 'react';

const sizeClasses = {
  sm: 'max-w-md',
  md: 'max-w-lg',
  lg: 'max-w-2xl',
  xl: 'max-w-4xl',
  full: 'max-w-full mx-4',
};

export function GlassModal({
  isOpen,
  onClose,
  children,
  title,
  className,
  size = 'md',
  closeOnBackdrop = true,
  showCloseButton = true,
}: GlassModalProps) {
  // Close on Escape key
  useEffect(() => {
    const handleEscape = (e: KeyboardEvent) => {
      if (e.key === 'Escape' && isOpen) {
        onClose();
      }
    };

    document.addEventListener('keydown', handleEscape);
    return () => document.removeEventListener('keydown', handleEscape);
  }, [isOpen, onClose]);

  // Prevent body scroll when modal is open
  useEffect(() => {
    if (isOpen) {
      document.body.style.overflow = 'hidden';
    } else {
      document.body.style.overflow = 'unset';
    }

    return () => {
      document.body.style.overflow = 'unset';
    };
  }, [isOpen]);

  return (
    <AnimatePresence>
      {isOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4">
          {/* Backdrop */}
          <motion.div
            className="absolute inset-0"
            style={{
              background: 'rgba(0, 0, 0, 0.3)',
              backdropFilter: 'blur(13px)',
            }}
            onClick={closeOnBackdrop ? onClose : undefined}
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.2 }}
          />

          {/* Modal */}
          <motion.div
            className={cn(
              'relative w-full galileo-modal',
              'bg-white/80 backdrop-blur-[45px] rounded-[32px]',
              'shadow-[0_8px_32px_0_rgba(100,100,100,0.15)]',
              'border border-white/30',
              sizeClasses[size],
              className
            )}
            initial={{ opacity: 0, scale: 0.9, y: 20 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.9, y: 20 }}
            transition={{ duration: 0.3, ease: 'easeOut' }}
          >
            {/* Close Button */}
            {showCloseButton && (
              <button
                onClick={onClose}
                className={cn(
                  'absolute top-4 right-4 p-2 rounded-full',
                  'galileo-glass hover:galileo-glass-hover',
                  'transition-all duration-200',
                  'focus:outline-none focus:ring-2 focus:ring-blue-500'
                )}
              >
                <X className="w-5 h-5" />
              </button>
            )}

            {/* Title */}
            {title && (
              <div className="px-6 pt-6 pb-4 border-b border-white/20">
                <h2 className="text-2xl font-bold text-galileo-text-primary">
                  {title}
                </h2>
              </div>
            )}

            {/* Content */}
            <div className={cn('p-6', title && 'pt-4')}>
              {children}
            </div>
          </motion.div>
        </div>
      )}
    </AnimatePresence>
  );
}
