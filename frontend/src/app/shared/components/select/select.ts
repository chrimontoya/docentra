import {Component, input, linkedSignal, OnChanges, output, signal, SimpleChanges} from '@angular/core';
import {MatFormField, MatLabel} from '@angular/material/input';
import {MatOption, MatSelect} from '@angular/material/select';
import {SelectFieldConfig} from '../../forms/form-field-config';

@Component({
  imports: [
    MatFormField,
    MatLabel,
    MatSelect,
    MatOption
  ],
  selector: 'app-select',
  styleUrl: './select.scss',
  templateUrl: './select.html',
})
export class Select<T> implements OnChanges {
  readonly config = input.required<SelectFieldConfig<T>>();
  selected = linkedSignal(() => this.config()?.selectedValue)
  valueChanged = output<any>();

  ngOnChanges(changes: SimpleChanges) {
    console.log(changes);
  }

  selectedValueChanged (){
    this.valueChanged.emit(this.selected());
  }
}
