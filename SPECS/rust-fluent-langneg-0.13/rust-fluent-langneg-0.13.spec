# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name fluent-langneg
%global full_version 0.13.1
%global pkgname fluent-langneg-0.13

Name:           rust-fluent-langneg-0.13
Version:        0.13.1
Release:        %autorelease
Summary:        Rust crate "fluent-langneg"
License:        Apache-2.0 OR MIT
URL:            http://projectfluent.org/
#!RemoteAsset:  sha256:7eebbe59450baee8282d71676f3bfed5689aeab00b27545e83e5f14b1195e8b0
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(unic-langid-0.9/default) >= 0.9.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "fluent-langneg"

%package     -n %{name}+cldr
Summary:        Language and locale negotiation - feature "cldr"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(unic-langid-0.9/likelysubtags) >= 0.9.0
Provides:       crate(%{pkgname}/cldr) = %{version}

%description -n %{name}+cldr
This metapackage enables feature "cldr" for the Rust fluent-langneg crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
