import { listRows } from '../store';
import { renderTable } from './table';
export function exportCommand(argv: string[]): string {
  const rows = listRows();
  return renderTable(rows);
}
