# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name sentry-core
%global full_version 0.46.1
%global pkgname sentry-core-0.46

Name:           rust-sentry-core-0.46
Version:        0.46.1
Release:        %autorelease
Summary:        Rust crate "sentry-core"
License:        MIT
URL:            https://sentry.io/welcome/
#!RemoteAsset:  sha256:26ab054c34b87f96c3e4701bea1888317cde30cc7e4a6136d2c48454ab96661c
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(sentry-types-0.46/default) >= 0.46.1
Requires:       crate(serde-1/default) >= 1.0.104
Requires:       crate(serde-1/derive) >= 1.0.104
Requires:       crate(serde-json-1/default) >= 1.0.46
Requires:       crate(url-2/default) >= 2.1.1

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/logs) = %{version}
Provides:       crate(%{pkgname}/release-health) = %{version}

%description
Source code for takopackized Rust crate "sentry-core"

%package     -n %{name}+log
Summary:        Core Sentry library used for instrumentation and integration development - feature "log"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(log-0.4/default) >= 0.4.8
Requires:       crate(log-0.4/std) >= 0.4.8
Provides:       crate(%{pkgname}/log) = %{version}

%description -n %{name}+log
This metapackage enables feature "log" for the Rust sentry-core crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+rand
Summary:        Core Sentry library used for instrumentation and integration development - feature "rand" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(rand-0.9/default) >= 0.9.0
Provides:       crate(%{pkgname}/client) = %{version}
Provides:       crate(%{pkgname}/rand) = %{version}

%description -n %{name}+rand
This metapackage enables feature "rand" for the Rust sentry-core crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "client" feature.

%package     -n %{name}+test
Summary:        Core Sentry library used for instrumentation and integration development - feature "test"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/client) = %{version}
Requires:       crate(%{pkgname}/release-health) = %{version}
Provides:       crate(%{pkgname}/test) = %{version}

%description -n %{name}+test
This metapackage enables feature "test" for the Rust sentry-core crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+uuid
Summary:        Core Sentry library used for instrumentation and integration development - feature "uuid"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(uuid-1/default) >= 1.0.0
Requires:       crate(uuid-1/serde) >= 1.0.0
Requires:       crate(uuid-1/v4) >= 1.0.0
Provides:       crate(%{pkgname}/uuid) = %{version}

%description -n %{name}+uuid
This metapackage enables feature "uuid" for the Rust sentry-core crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
