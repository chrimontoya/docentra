import {FormFieldConfig} from '../../../../shared/forms/form-field-config';

export const UPLOAD_FIELDS: FormFieldConfig[] = [
  {
    type: 'select',
    name: 'folderId',
    label: 'Carpeta',
    appearance: 'outline',
    placeholder: 'Selecciona una carpeta',
    options: [
      { label: 'Sin carpeta', value: '', },
      { label: 'Contratos', value: 'contracts' },
    ],
    multiple: false,
  },
  {
    type: 'select',
    name: 'tagId',
    label: 'Etiquetas (opcional)',
    appearance: 'outline',
    placeholder: 'Seleccione una etiqueta',
    options: [
      { label: 'Sin etiqueta', value: 'Sin etiqueta', },
      { label: 'Importante', value: 'Importante' },
    ],
    multiple: false,
  },
];
