import { Anchor, Text } from '@mantine/core';

const BUILDING_CODES_COMPLIANCE_HREF =
  'https://codes.iccsafe.org/content/IBC2024P1';

export function Disclaimer() {
  return (
    <Text align="center" mt="xs" fz="xs" color="dimmed">
      ibcChat is a research project designed to answer questions about the{' '}
      <Anchor
        href={BUILDING_CODES_COMPLIANCE_HREF}
        target="_blank"
        rel="norefferer"
      >
        US International Building Code (IBC)
      </Anchor>{' '}
      and related building regulations. This is a demonstration with sample data. 
      Use at your own discretion. Always consult official IBC documentation for compliance.
    </Text>
  );
}
