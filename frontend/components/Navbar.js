import Link from "next/link";

export default function Navbar({ user, isAdmin }) {
  return (
    <nav style={{ padding: "10px", borderBottom: "1px solid #ccc" }}>
      <Link href="/">Home</Link> |{" "}
      {user ? (
        <>
          <Link href="/dashboard">Dashboard</Link> |{" "}
          {isAdmin && <Link href="/admin">Admin</Link>} |{" "}
          <button onClick={() => { localStorage.removeItem("token"); location.reload(); }}>
            Logout
          </button>
        </>
      ) : (
        <Link href="/login">Login</Link>
      )}
    </nav>
  );
}
