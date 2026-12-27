import { Box, Card } from '@datalayer/primer-addons';
import { AlertIcon, CheckCircleIcon, SkipIcon, XCircleIcon } from '@primer/octicons-react';
import { Heading, Label, Text } from '@primer/react';
import { direction, Pair, rows as compareRows } from '../../bench/compare';
import { formatValue, HEADLINE } from '../../bench/metrics';
import { paramsLabel, ResultRecord, Summary } from '../../bench/results';
import { BACKEND_COLORS, ComparisonChart } from './ComparisonChart';

const cell = (summary: Summary | undefined, unit: Parameters<typeof formatValue>[1]): string => {
  if (!summary) {
    return '-';
  }
  const median = formatValue(summary.median, unit);
  return summary.values.length > 1 && summary.min !== summary.max
    ? `${median} [${formatValue(summary.min, unit)} .. ${formatValue(summary.max, unit)}]`
    : median;
};

/** What a backend's run came to: an icon and words, never a colour alone. */
const Outcome = ({ record }: { record: ResultRecord }): JSX.Element => {
  const { status } = record;
  // Not converged, or converged to another value than expected: both are
  // failures of the solution under test, and say what was found.
  const wrong = status === 'diverged' || status === 'wrong-value';
  const failed = wrong || status === 'timeout' || status === 'error';
  const Icon = status === 'ok' ? CheckCircleIcon : wrong ? XCircleIcon : failed ? AlertIcon : SkipIcon;
  const color = status === 'ok' ? 'success.fg' : failed ? 'danger.fg' : 'fg.muted';
  const words =
    status === 'ok'
      ? 'converged, as expected'
      : status === 'wrong-value'
        ? `converged to another value: ${record.difference ?? record.anomalies.join('; ')}`
        : status === 'diverged'
          ? `did not converge: ${record.anomalies.join('; ')}`
          : `${status}: ${record.error ?? ''}`;
  return (
    <Box display="flex" alignItems="flex-start" sx={{ gap: 2 }} mb={1}>
      <Box
        mt="5px"
        width={10}
        height={10}
        borderRadius={2}
        flexShrink={0}
        style={{ background: BACKEND_COLORS[record.backend] }}
      />
      <Text fontWeight="bold">{record.backend}</Text>
      <Box color={color} display="flex" alignItems="center" sx={{ gap: 1 }}>
        <Icon size={16} />
        <Text>{words}</Text>
      </Box>
    </Box>
  );
};

type Props = {
  pair: Pair;
  metrics?: string[];
};

/** One scenario at one level: the verdicts, the chart and the table of both backends. */
export const ScenarioCard = ({ pair, metrics = HEADLINE }: Props): JSX.Element => {
  const { base, other } = pair;
  const table = compareRows(pair, metrics);
  return (
    <Card border shadow="none" p={3} mb={3}>
      <Box display="flex" alignItems="center" flexWrap="wrap" sx={{ gap: 2 }} mb={1}>
        <Heading as="h3" sx={{ fontSize: 2 }}>
          {base.title}
        </Heading>
        <Label>{base.level}</Label>
        {base.trouble && <Label variant="attention">{base.trouble}</Label>}
        <Text color="fg.muted" fontSize={0}>
          {paramsLabel(base.params)} · {base.runtime} · {base.repetitions} repetitions
        </Text>
      </Box>
      <Outcome record={base} />
      <Outcome record={other} />
      {table.some(row => row.base && row.other) && (
        <>
          <Text as="p" color="fg.muted" fontSize={0} mt={2} mb={0}>
            Each metric is scaled to the larger of the two backends. Lower is better, except for throughput.
          </Text>
          <ComparisonChart rows={table} baseName={base.backend} otherName={other.backend} />
          <Box as="table" width="100%" fontSize={0} mt={2} sx={{ borderCollapse: 'collapse' }}>
            <thead>
              <tr>
                {['Metric', base.backend, other.backend, `${other.backend}/${base.backend}`, ''].map(title => (
                  <Box as="th" key={title} textAlign="left" py={1} pr={3} color="fg.muted">
                    {title}
                  </Box>
                ))}
              </tr>
            </thead>
            <tbody>
              {table.map(row => (
                <Box as="tr" key={row.metric} borderTop="1px solid" borderColor="border.muted">
                  <Box as="td" py={1} pr={3}>
                    {row.label}
                  </Box>
                  <Box as="td" py={1} pr={3}>
                    {cell(row.base, row.unit)}
                  </Box>
                  <Box as="td" py={1} pr={3}>
                    {cell(row.other, row.unit)}
                  </Box>
                  <Box as="td" py={1} pr={3}>
                    {row.ratio === null ? '-' : `${row.ratio.toFixed(2)}x`}
                  </Box>
                  <Box as="td" py={1} color="fg.muted">
                    {direction(row, other.backend)}
                  </Box>
                </Box>
              ))}
            </tbody>
          </Box>
        </>
      )}
    </Card>
  );
};

export default ScenarioCard;
