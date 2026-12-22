# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name test-log
%global full_version 0.2.19
%global pkgname test-log-0.2

Name:           rust-test-log-0.2
Version:        0.2.19
Release:        %autorelease
Summary:        Rust crate "test-log"
License:        Apache-2.0 OR MIT
URL:            https://github.com/d-e-s-o/test-log
#!RemoteAsset:  sha256:37d53ac171c92a39e4769491c4b4dde7022c60042254b5fc044ae409d34a24d4
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(test-log-macros-0.2/default) >= 0.2.19

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "test-log"

%package     -n %{name}+color
Summary:        Replacement of the #[test] attribute that initializes logging and/or tracing infrastructure before running tests - feature "color"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(env-logger-0.11/auto-color) >= 0.11.0
Requires:       crate(tracing-subscriber-0.3/ansi) >= 0.3.20
Requires:       crate(tracing-subscriber-0.3/env-filter) >= 0.3.20
Requires:       crate(tracing-subscriber-0.3/fmt) >= 0.3.20
Provides:       crate(%{pkgname}/color) = %{version}

%description -n %{name}+color
This metapackage enables feature "color" for the Rust test-log crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Replacement of the #[test] attribute that initializes logging and/or tracing infrastructure before running tests - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/color) = %{version}
Requires:       crate(%{pkgname}/log) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust test-log crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+log
Summary:        Replacement of the #[test] attribute that initializes logging and/or tracing infrastructure before running tests - feature "log"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(env-logger-0.11) >= 0.11.0
Requires:       crate(test-log-macros-0.2/log) >= 0.2.19
Requires:       crate(tracing-subscriber-0.3/env-filter) >= 0.3.20
Requires:       crate(tracing-subscriber-0.3/fmt) >= 0.3.20
Requires:       crate(tracing-subscriber-0.3/tracing-log) >= 0.3.20
Provides:       crate(%{pkgname}/log) = %{version}

%description -n %{name}+log
This metapackage enables feature "log" for the Rust test-log crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+trace
Summary:        Replacement of the #[test] attribute that initializes logging and/or tracing infrastructure before running tests - feature "trace"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(test-log-macros-0.2/trace) >= 0.2.19
Requires:       crate(tracing-subscriber-0.3/env-filter) >= 0.3.20
Requires:       crate(tracing-subscriber-0.3/fmt) >= 0.3.20
Provides:       crate(%{pkgname}/trace) = %{version}

%description -n %{name}+trace
This metapackage enables feature "trace" for the Rust test-log crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+unstable
Summary:        Replacement of the #[test] attribute that initializes logging and/or tracing infrastructure before running tests - feature "unstable"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(test-log-macros-0.2/unstable) >= 0.2.19
Provides:       crate(%{pkgname}/unstable) = %{version}

%description -n %{name}+unstable
This metapackage enables feature "unstable" for the Rust test-log crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
