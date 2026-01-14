export default function ApplicationForm({ step, formData, setFormData }) {
  switch(step) {
    case 1:
      return <input placeholder="Full Name" value={formData.name} onChange={e=>setFormData({...formData,name:e.target.value})} />;
    case 2:
      return <input placeholder="Passport Number" value={formData.passport} onChange={e=>setFormData({...formData,passport:e.target.value})} />;
    case 3:
      return <input type="file" onChange={e=>setFormData({...formData,passportFile:e.target.files[0]})} />;
    default:
      return <div>Review & Submit</div>;
  }
}
