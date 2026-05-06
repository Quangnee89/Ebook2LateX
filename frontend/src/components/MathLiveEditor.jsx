import { useEffect, useRef } from "react";
import "mathlive";

export default function MathLiveEditor({ latex, onChange }) {
  const mathFieldRef = useRef(null);

  useEffect(() => {
    const field = mathFieldRef.current;
    if (!field) return;

    if ((field.value ?? "") !== (latex ?? "")) {
      field.value = latex ?? "";
    }
  }, [latex]);

  useEffect(() => {
    const field = mathFieldRef.current;
    if (!field) return;

    const handleInput = () => onChange(field.value ?? "");
    field.addEventListener("input", handleInput);

    return () => {
      field.removeEventListener("input", handleInput);
    };
  }, [onChange]);

  return <math-field ref={mathFieldRef}></math-field>;
}

