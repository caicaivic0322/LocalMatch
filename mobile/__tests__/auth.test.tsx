import React from 'react';
import { render, fireEvent } from '@testing-library/react-native';

import { PhoneEmailScreen } from '../src/screens/Auth/PhoneEmailScreen';

test('shows error when destination empty', () => {
  const { getByText } = render(<PhoneEmailScreen navigation={{ navigate: jest.fn() }} />);
  fireEvent.press(getByText('下一步'));
  getByText('请输入手机号或邮箱');
});
