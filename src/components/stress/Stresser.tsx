import { observer } from 'mobx-react';
import { ThemeProvider, BaseStyles, Box } from '@primer/react';
import { UnderlineNav } from '@primer/react';
import { JupyterBaseIcon } from '@datalayer/icons-react';
import TestTab from './tabs/TesterTab';
import appState from "../../state";

const Stresser = observer((): JSX.Element => {
  return (
    <>
      <ThemeProvider>
        <BaseStyles>
          <Box>
            <UnderlineNav aria-current="page" aria-label="Jupyter RTC Test">
              <UnderlineNav.Item
                aria-current="page"
                aria-label="tester"
                icon={() => <JupyterBaseIcon colored/>}
                onSelect={e => {
                  appState.setTab(2);
                  e.preventDefault();
                }}
              >
                Tests
              </UnderlineNav.Item>
            </UnderlineNav>
            <Box p={3}>
              <TestTab />
            </Box>
          </Box>
        </BaseStyles>
      </ThemeProvider>
    </>
  );
});

export default Stresser;
