from compliance_checker.runner import CheckSuite, ComplianceChecker


def test_checker_errors_reported_once_per_dataset(monkeypatch, capsys, checksuite_setup):
    def run_all(self, dataset, *args):
        errors = {}
        if dataset != "clean":
            errors["check_data"] = (ValueError(dataset), None)
        return {"cf": ([], errors)}

    monkeypatch.setattr(CheckSuite, "load_dataset", lambda self, loc: loc)
    monkeypatch.setattr(CheckSuite, "run_all", run_all)

    _, errors = ComplianceChecker.run_checker(
        ds_loc=["first", "second", "clean"],
        checker_names=["cf"],
        verbose=0,
        criteria="normal",
        output_format=["json_new", "text"],
    )

    assert errors
    stderr = capsys.readouterr().err
    assert stderr.count("cf.check_data: first") == 1
    assert stderr.count("cf.check_data: second") == 1
