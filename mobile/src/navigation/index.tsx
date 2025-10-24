import React from 'react';
import { createNativeStackNavigator } from '@react-navigation/native-stack';
import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';

import { PhoneEmailScreen } from '../screens/Auth/PhoneEmailScreen';
import { CodeVerifyScreen } from '../screens/Auth/CodeVerifyScreen';
import { ProfileSetupScreen } from '../screens/Profile/ProfileSetupScreen';
import { DiscoverListScreen } from '../screens/Discover/DiscoverListScreen';
import { MatchesScreen } from '../screens/Matches/MatchesScreen';
import { ConversationListScreen } from '../screens/Matches/ConversationListScreen';
import { ConversationDetailScreen } from '../screens/Chat/ConversationDetailScreen';

const AuthStack = createNativeStackNavigator();
const Tab = createBottomTabNavigator();

const MatchesStack = createNativeStackNavigator();

const MatchesNavigator = () => (
  <MatchesStack.Navigator>
    <MatchesStack.Screen name="Matches" component={MatchesScreen} />
    <MatchesStack.Screen name="ConversationList" component={ConversationListScreen} />
    <MatchesStack.Screen name="ConversationDetail" component={ConversationDetailScreen} />
  </MatchesStack.Navigator>
);

const MainTabs = () => (
  <Tab.Navigator>
    <Tab.Screen name="Discover" component={DiscoverListScreen} />
    <Tab.Screen name="MatchesTab" component={MatchesNavigator} />
    <Tab.Screen name="ProfileTab" component={ProfileSetupScreen} />
  </Tab.Navigator>
);

export const AppNavigator = () => (
  <AuthStack.Navigator screenOptions={{ headerShown: false }}>
    <AuthStack.Screen name="PhoneEmail" component={PhoneEmailScreen} />
    <AuthStack.Screen name="CodeVerify" component={CodeVerifyScreen} />
    <AuthStack.Screen name="ProfileSetup" component={ProfileSetupScreen} />
    <AuthStack.Screen name="Main" component={MainTabs} />
  </AuthStack.Navigator>
);
