import { ValidatorFn } from '@angular/forms';

export interface FormFieldBase {
  name: string;
  label: string;
  placeholder?: string;
  required?: boolean;
  appearance: 'fill' | 'outline';
  validators?: ValidatorFn[];
}

export interface SelectOption {
  label: string;
  value: string;
}

export interface InputFieldConfig extends FormFieldBase {
  type: 'text' | 'email' | 'password';
  autocomplete?: string;
}

export interface SelectFieldConfig<T = string> extends FormFieldBase {
  type: 'select';
  options: readonly SelectOption[];
  multiple?: boolean;
  selectedValue?: T;
}

export type FormFieldConfig<T = string> = InputFieldConfig | SelectFieldConfig<T>;
