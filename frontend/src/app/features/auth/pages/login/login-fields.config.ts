import {FormFieldConfig} from '../../../../shared/forms/form-field-config';

export const LOGIN_FIELDS: FormFieldConfig[] = [
  { name: 'username', label: 'Correo electrónico', type: 'email', required: true, appearance: 'outline' },
  { name: 'password', label: 'Contraseña', type: 'password', required: true, appearance: 'outline' },
];
