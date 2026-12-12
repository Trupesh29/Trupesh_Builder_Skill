import { Button } from "./ui/Button";

export function SaveButton({ onClick }: { onClick: () => void }) {
  return (
    <Button variant="primary" onClick={onClick}>
      Submit
    </Button>
  );
}
