export default function AdminTable({ applications, onApprove, onReject }) {
  return (
    <table border="1" cellPadding="5">
      <thead>
        <tr>
          <th>ID</th>
          <th>User</th>
          <th>Status</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        {applications.map(app => (
          <tr key={app.id}>
            <td>{app.id}</td>
            <td>{app.user_email}</td>
            <td>{app.status}</td>
            <td>
              {app.status === "needs_review" && (
                <>
                  <button onClick={() => onApprove(app.id)}>Approve</button>
                  <button onClick={() => onReject(app.id)}>Reject</button>
                </>
              )}
            </td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
