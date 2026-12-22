# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name divan
%global full_version 0.1.21
%global pkgname divan-0.1

Name:           rust-divan-0.1
Version:        0.1.21
Release:        %autorelease
Summary:        Rust crate "divan"
License:        MIT OR Apache-2.0
URL:            https://github.com/nvzqz/divan
#!RemoteAsset:  sha256:a405457ec78b8fe08b0e32b4a3570ab5dff6dd16eb9e76a5ee0a9d9cbd898933
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(cfg-if-1/default) >= 1.0.0
Requires:       crate(clap-4/env) >= 4.0.0
Requires:       crate(clap-4/std) >= 4.0.0
Requires:       crate(condtype-1/default) >= 1.3.0
Requires:       crate(divan-macros-0.1/default) >= 0.1.21
Requires:       crate(libc-0.2/default) >= 0.2.148
Requires:       crate(regex-lite-0.1/std) >= 0.1.0
Requires:       crate(regex-lite-0.1/string) >= 0.1.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/dyn-thread-local) = %{version}
Provides:       crate(%{pkgname}/internal-benches) = %{version}

%description
Source code for takopackized Rust crate "divan"

%package     -n %{name}+help
Summary:        Statistically-comfy benchmarking library - feature "help"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(clap-4/env) >= 4.0.0
Requires:       crate(clap-4/help) >= 4.0.0
Requires:       crate(clap-4/std) >= 4.0.0
Provides:       crate(%{pkgname}/help) = %{version}

%description -n %{name}+help
This metapackage enables feature "help" for the Rust divan crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+wrap-help
Summary:        Statistically-comfy benchmarking library - feature "wrap_help" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/help) = %{version}
Requires:       crate(clap-4/env) >= 4.0.0
Requires:       crate(clap-4/std) >= 4.0.0
Requires:       crate(clap-4/wrap-help) >= 4.0.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/wrap-help) = %{version}

%description -n %{name}+wrap-help
This metapackage enables feature "wrap_help" for the Rust divan crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
