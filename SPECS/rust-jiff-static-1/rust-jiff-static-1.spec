# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name jiff-static
%global full_version 1.0.3
%global pkgname jiff-static-1

Name:           rust-jiff-static-1
Version:        1.0.3
Release:        %autorelease
Summary:        Rust crate "jiff-static"
License:        Unlicense OR MIT
URL:            https://github.com/BurntSushi/jiff/tree/master/crates/jiff-static
#!RemoteAsset:  sha256:4996f71e569e3a3e32b925c28ef8f0027dc30bb1d594b33eeda409eea185f5c8
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(jiff-core-1/default) >= 1.0.2
Requires:       crate(proc-macro2-1/default) >= 1.0.93
Requires:       crate(quote-1/default) >= 1.0.38
Requires:       crate(syn-3/default) >= 3.0.3

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/perf-inline) = %{version}
Provides:       crate(%{pkgname}/tz-fat) = %{version}

%description
Source code for takopackized Rust crate "jiff-static"

%package     -n %{name}+tzdb
Summary:        Create static TimeZone values for Jiff (useful in core-only environments) - feature "tzdb"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(jiff-tzdb-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/tzdb) = %{version}

%description -n %{name}+tzdb
This metapackage enables feature "tzdb" for the Rust jiff-static crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
