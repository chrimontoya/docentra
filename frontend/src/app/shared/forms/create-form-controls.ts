import {FormGroup, ValidatorFn, FormControl, Validators} from "@angular/forms";
import {FormFieldConfig} from './form-field-config';


export const createFormControl = (form: FormGroup, fields: FormFieldConfig[]) => {
  fields.forEach(field => {
    const validators: ValidatorFn[] = [];

    if (field.required) validators.push(Validators.required);
    if (field.type === 'email') validators.push(Validators.email);

    form.addControl(field.name, new FormControl('', {validators: validators}))
  });
}
