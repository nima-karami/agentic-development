import { exportCommand } from '../../src/cli/export';
import { test, expect } from 'vitest';
test('prints a table', () => { expect(exportCommand([])).toContain('| id |'); });
