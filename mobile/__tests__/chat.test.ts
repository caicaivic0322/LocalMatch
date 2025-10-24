import React from 'react';
import { render, fireEvent, waitFor } from '@testing-library/react-native';

import { ConversationDetailScreen } from '../src/screens/Chat/ConversationDetailScreen';

jest.mock('../src/api/client', () => ({
  sendMessage: jest.fn(() => Promise.resolve({ data: { id: 1, body_text: 'hello', type: 'text' } }))
}));

test('send button clears input', async () => {
  const { getByPlaceholderText, getByText } = render(
    <ConversationDetailScreen route={{ params: { matchId: 1 } }} />
  );
  fireEvent.changeText(getByPlaceholderText('说点什么吧'), 'hello');
  fireEvent.press(getByText('发送'));
  await waitFor(() => {
    expect(getByPlaceholderText('说点什么吧').props.value).toBe('');
  });
});
