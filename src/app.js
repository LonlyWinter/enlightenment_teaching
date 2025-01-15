import { SignApp } from './apps/sign/sign';

export const App = (props) => {
    return <>
        <SignApp sign="en" />
        <SignApp sign="ch" />
    </>;
}