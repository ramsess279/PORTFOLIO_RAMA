import { useState } from "react";
import "./DeviceFrame.css";

export const DeviceFrame = ({ src, alt, loading = "lazy", mobile = false }: {
  src: string; alt: string; loading?: "lazy" | "eager"; mobile?: boolean;
}) => {
  const [portrait, setPortrait] = useState(mobile);
  return <div className={`device-frame ${portrait ? "device-frame--phone" : "device-frame--computer"}`}>
    <div className="device-frame__screen"><img src={src} alt={alt} loading={loading} decoding="async" onLoad={(event) => {
      const image = event.currentTarget;
      setPortrait(image.naturalHeight > image.naturalWidth * 1.35);
    }} /></div>
  </div>;
};
