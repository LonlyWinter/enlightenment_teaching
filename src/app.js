import { ReadApp } from './apps/read/read';
import { SignApp } from './apps/sign/sign';

export const App = (props) => {
    return <>
        <SignApp sign="en" /><br/><br/><br/>
        <SignApp sign="ch" /><br/><br/><br/><br/><br/><br/>
        <ReadApp /><br/><br/><br/>
    </>;
}