import { ReactWidget } from '@jupyterlab/apputils';
import Dashboard from '../components/dashboard/Dashboard';
import { requestAPI } from './handler';

export class JupyterRTCTestWidget extends ReactWidget {
  constructor() {
    super();
    this.addClass('jupyter-rtc-test-container');
  }

  render(): JSX.Element {
    return <Dashboard fetchJSON={requestAPI} />;
  }
}
