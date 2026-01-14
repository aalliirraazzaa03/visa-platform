import { useState } from "react";
import { useRouter } from "next/router";

export default function Review() {
  const router = useRouter();
  const step1 = JSON.parse(localStorage.getItem("appStep1") || "{}");
  const step2 = JSON.parse(localStorage.getItem("appStep2") || "{}");
  const [status, setStatus] = useState("");

  const handleSubmit = async () => {
    const formData = new FormData();
    formData.append("name", step1.name);
    formData.append("email", step1.email);
    formData.append("passport", step2.passport);
    formData.append("passportFile", step2.passportFile);
    formData.append("photoFile", step2.photoFile);

    const token = localStorage.getItem("token");

    const res = await fetch("/applications/create", {
      method: "POST",
      headers: { Authorization: `Bearer ${token}` },
      body: formData
    });

    if (res.ok) setStatus("Application submitted successfully!");
    else setStatus("Failed to submit.");
  };

  return (
    <div>
      <h2>Review & Submit</h2>
      <p><strong>Name:</strong> {step1.name}</p>
      <p><strong>Email:</strong> {step1.email}</p>
      <p><strong>Passport Number:</strong> {step2.passport}</p>
      <p><strong>Passport File:</strong> {step2.passportFile?.name}</p>
      <p><strong>Photo File:</strong> {step2.photoFile?.name}</p>
      <button onClick={() => router.push("/application/step2")}>Back</button>
      <button onClick={handleSubmit}>Submit</button>
      <p>{status}</p>
    </div>
  );
}
