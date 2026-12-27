import { createRoot } from 'react-dom/client';
import Dashboard from './dashboard/Dashboard';

/** Read a path of the server extension, with the token of the page's configuration. */
const fetchJSON = async <T,>(path: string): Promise<T> => {
  const config = JSON.parse(document.getElementById('datalayer-config-data')?.textContent || '{}');
  const base = (config.jupyterServerUrl || '').replace(/\/$/, '');
  const response = await fetch(`${base}/jupyter_rtc_test/${path}`, {
    headers: config.jupyterServerToken ? { Authorization: `token ${config.jupyterServerToken}` } : {},
  });
  if (!response.ok) {
    throw new Error(`${response.status} ${response.statusText}`);
  }
  return response.json();
};

const root = createRoot(document.getElementById('root') as HTMLElement);

root.render(<Dashboard fetchJSON={fetchJSON} />);
