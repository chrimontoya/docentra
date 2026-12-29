export interface FormFieldConfig {
  name: string;
  label: string;
  placeholder?: string;
  type: 'text' | 'email' | 'password';
  required?: boolean;
  appearance: 'fill' | 'outline';
  autocomplete?: string;
}
