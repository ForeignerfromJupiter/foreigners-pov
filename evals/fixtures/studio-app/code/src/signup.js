// Signup rules. Release 3.2 made the phone number and SMS code required for everyone.
export const PHONE_REQUIRED = true;

export function validateSignup({ name, email, phone, code }) {
  const errors = {};
  if (!name || !name.trim()) errors.name = "Enter your name";
  if (!email || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) errors.email = "Enter a valid email";
  if (PHONE_REQUIRED) {
    if (!phone || !/^\+?[0-9 ]{8,15}$/.test(phone)) errors.phone = "Enter your phone number";
    else if (!code || !/^[0-9]{6}$/.test(code)) errors.code = "Enter the 6-digit code we texted you";
  }
  return { ok: Object.keys(errors).length === 0, errors };
}

export function track(event, props = {}) {
  // Stand-in for the Mixpanel SDK call.
  return { event, props };
}
