import React, { useState, useRef } from 'react';
import { Button, Slider, notification } from 'antd';
import SignatureCanvas from 'react-signature-canvas';
import { ocr } from '../server';
import './sign.css';

export const Signature = (props) => {
    const [pen_size, set_pen_size] = useState(props.pen || 4.5);
    const ref = props.sign_ref || useRef();

    const width = props.width || document.body.clientWidth;
    const height = props.height || 300;
    const background = props.img ? {
        backgroundImage: "url('" + props.img + "')",
        backgroundSize: "contain",
        backgroundPosition: "center",
        backgroundRepeat: "no-repeat"
    } : {};
    // console.log("bg", background);
    background["width"] = width;
    background["height"] = height;
    
    const change = (v) => {
        // console.log("change pen size: ", v);
        set_pen_size(v);
    }

    return <>
        <div
            style={{
                width: background["width"],
                margin: "0 auto"
            }}
        >
            <div
                id="sign_container"
                style={background}
            >
            <SignatureCanvas
                ref={ref}
                penColor='black'
                minWidth={pen_size-0.1}
                maxWidth={pen_size+0.1}
                canvasProps={{
                    width: width,
                    height: height,
                    className: 'sigCanvas'
                }}
            />
            </div>
            <Slider
                velocityFilterWeight={0.1}
                step={0.5}
                max={8.0}
                min={2.0}
                tooltip={{
                    open: true,
                    placement: "bottom"
                }}
                defaultValue={pen_size}
                onChangeComplete={change}
            />
        </div>
    </>;
}

export const SignApp = (props) => {
    const sign_type = props.sign === "en" ? "en" : "ch";
    const width = sign_type == "en" ? 520 : 300;
    const height = sign_type == "en" ? 220 : 300;
    const pen = sign_type == "en" ? 3.0 : 4.5;

    const ref = useRef();
    const [ocr_data, set_ocr_data] = useState([]);


    const confirm = () => {
        if (ref.current.isEmpty()) {
            notification['error']({
                duration: 1,
                message: "数据为空！",
                description: null
            });
            return;
        }
        ocr(
            ref.current.toDataURL(),
            sign_type,
            set_ocr_data,
        )
    }
    const clear = () => {
        ref.current.clear();
        set_ocr_data("");
    }
    console.log("ocr_data", ocr_data);
    return <>
        <br/><br/>
        <Signature
            sign_ref={ref}
            img={process.env.PUBLIC_URL + '/assets/' + sign_type + '.jpg'}
            width={width}
            height={height}
            pen={pen}
        />
        <br/><br/>
        <div style={{
            width: 150,
            margin: '0 auto'
        }} >
            <Button onClick={clear} >清空</Button> &nbsp;&nbsp;
            <Button onClick={confirm} >识别</Button>
            <br/><br/>
            {ocr_data.length > 0 ? ocr_data[0][0] + "，相似：" + ((ocr_data[0][1] * 100).toFixed(1)) + "%" : ""}
        </div>
    </>;
}