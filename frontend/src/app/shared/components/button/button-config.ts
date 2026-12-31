export type ButtonVariant =
  | 'text'
  | 'elevated'
  | 'outlined'
  | 'filled'
  | 'tonal';

export interface ButtonConfig{
  label?: string;
  variant?: ButtonVariant;
  color?: 'primary' | 'accent' | 'warn';
  icon?: string;
  iconOnly?: boolean;
  ariaLabel?: string;
  disabled?: boolean;
  nativeType?: 'button' | 'submit' | 'reset';
  onClick: () => void;
  miniFab?: boolean;
  extendedFab?: boolean;
}
