import { Component } from '@angular/core';
import {FileUploadControl, FileUploadModule, FileUploadValidators} from '@iplab/ngx-file-upload';
import {Select} from '../../../../shared/components/select/select';
import {UPLOAD_FIELDS} from './upload-fields.config';

@Component({
  imports: [
    FileUploadModule,
    Select,
  ],
  selector: 'app-upload-files',
  styleUrl: './upload-files.scss',
  templateUrl: './upload-files.html',
})
export class UploadFiles {

  public readonly fileUploadControl = new FileUploadControl(
    { multiple: false },
    FileUploadValidators.fileSize(80000)
  );

  fields = UPLOAD_FIELDS;
}
