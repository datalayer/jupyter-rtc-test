import { Box } from '@datalayer/primer-addons';
import { FileIcon, GraphIcon } from '@primer/octicons-react';
import { BaseStyles, Button, Flash, FormControl, Heading, SegmentedControl, Select, Text, ThemeProvider } from '@primer/react';
import { ChangeEvent, useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { pairBackends } from '../../bench/compare';
import { paramsLabel, parseRecords, ResultRecord } from '../../bench/results';
import { ScenarioCard } from './ScenarioCard';

const BASE = 'yjs';
const OTHER = 'loro';

type ResultSet = { name: string; modified: number; bytes: number };

type Props = {
  /** Fetch a path of the server extension, as JSON. Without it only files can be opened. */
  fetchJSON?: <T>(path: string) => Promise<T>;
};

const environmentLine = (record: ResultRecord | undefined): string => {
  const env = record?.environment;
  if (!env) {
    return '';
  }
  const versions = Object.entries(env.versions ?? {})
    .filter(([, version]) => version)
    .map(([name, version]) => `${name} ${version}`)
    .join(', ');
  const cap = env.memory_limit_bytes ? `, memory cap ${(env.memory_limit_bytes / 2 ** 30).toFixed(1)} GiB` : '';
  return `${env.runtime} ${env.python ?? env.node ?? ''} · ${env.cpu ?? ''} x${env.cpu_count ?? '?'}${cap} · ${versions}`;
};

/**
 * The comparison dashboard: the result sets of `jupyter rtc-test run`, Yjs and
 * Loro side by side per scenario and metric.
 */
export const Dashboard = ({ fetchJSON }: Props): JSX.Element => {
  const [sets, setSets] = useState<ResultSet[]>([]);
  const [selected, setSelected] = useState<string>('');
  const [records, setRecords] = useState<ResultRecord[]>([]);
  const [source, setSource] = useState<string>('');
  const [level, setLevel] = useState<string>('');
  const [error, setError] = useState<string>('');
  const fileInput = useRef<HTMLInputElement>(null);

  const show = useCallback((name: string, loaded: ResultRecord[]) => {
    setRecords(loaded);
    setSource(name);
    setLevel(loaded[0]?.level ?? '');
    setError('');
  }, []);

  useEffect(() => {
    if (!fetchJSON) {
      return;
    }
    fetchJSON<{ result_sets: ResultSet[] }>('results')
      .then(data => {
        setSets(data.result_sets);
        if (data.result_sets.length) {
          setSelected(data.result_sets[0].name);
        }
      })
      .catch(reason => setError(`The result sets could not be listed: ${reason}`));
  }, [fetchJSON]);

  useEffect(() => {
    if (!fetchJSON || !selected) {
      return;
    }
    fetchJSON<{ name: string; records: ResultRecord[] }>(`results/${selected}`)
      .then(data => show(data.name, data.records))
      .catch(reason => setError(`Result set ${selected} could not be read: ${reason}`));
  }, [fetchJSON, selected, show]);

  const openFile = useCallback(
    (event: ChangeEvent<HTMLInputElement>) => {
      const file = event.target.files?.[0];
      if (!file) {
        return;
      }
      file
        .text()
        .then(text => show(file.name, parseRecords(text)))
        .catch(reason => setError(`${file.name} is not a result set: ${reason}`));
    },
    [show],
  );

  const levels = useMemo(() => [...new Set(records.map(record => record.level))], [records]);
  const pairs = useMemo(
    () =>
      pairBackends(
        records.filter(record => record.level === level),
        BASE,
        OTHER,
      ).sort(
        (a, b) =>
          a.base.scenario.localeCompare(b.base.scenario) ||
          paramsLabel(a.base.params).localeCompare(paramsLabel(b.base.params)),
      ),
    [records, level],
  );

  return (
    <ThemeProvider>
      <BaseStyles>
        <Box p={3} maxWidth={1100} mx="auto">
          <Box display="flex" alignItems="center" sx={{ gap: 2 }} mb={2}>
            <GraphIcon size={24} />
            <Heading as="h2" sx={{ fontSize: 3 }}>
              Jupyter RTC Test: Yjs and Loro, side by side
            </Heading>
          </Box>
          <Box display="flex" alignItems="flex-end" flexWrap="wrap" sx={{ gap: 3 }} mb={3}>
            {sets.length > 0 && (
              <FormControl>
                <FormControl.Label>Result set</FormControl.Label>
                <Select value={selected} onChange={event => setSelected(event.target.value)}>
                  {sets.map(set => (
                    <Select.Option key={set.name} value={set.name}>
                      {set.name}
                    </Select.Option>
                  ))}
                </Select>
              </FormControl>
            )}
            <Button leadingVisual={FileIcon} onClick={() => fileInput.current?.click()}>
              Open a result file
            </Button>
            <input ref={fileInput} type="file" accept=".jsonl" hidden onChange={openFile} />
            {levels.length > 1 && (
              <SegmentedControl aria-label="Level" onChange={index => setLevel(levels[index])}>
                {levels.map(name => (
                  <SegmentedControl.Button key={name} selected={name === level}>
                    {name}
                  </SegmentedControl.Button>
                ))}
              </SegmentedControl>
            )}
          </Box>
          {error && (
            <Flash variant="danger" sx={{ mb: 3 }}>
              {error}
            </Flash>
          )}
          {records.length === 0 && !error && (
            <Text as="p" color="fg.muted">
              No result set yet. Run <code>jupyter rtc-test run --level crdt,notebook,wire</code>, then pick the result
              set here or open its <code>.jsonl</code> file.
            </Text>
          )}
          {records.length > 0 && (
            <Text as="p" color="fg.muted" fontSize={0}>
              {source} · {environmentLine(records[0])}
            </Text>
          )}
          {records.length > 0 && pairs.length === 0 && (
            <Text as="p" color="fg.muted">
              This result set has no scenario that ran on both {BASE} and {OTHER} at the {level} level.
            </Text>
          )}
          {pairs.map(pair => (
            <ScenarioCard
              key={`${pair.base.scenario} ${pair.base.runtime} ${paramsLabel(pair.base.params)}`}
              pair={pair}
            />
          ))}
        </Box>
      </BaseStyles>
    </ThemeProvider>
  );
};

export default Dashboard;
